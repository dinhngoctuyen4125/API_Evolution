"""Làm sạch đường tiến hóa trong data/{library}/migration_evolution.json (hậu xử lý output bước 6).

Quy tắc (không gọi LLM, chạy lại nhiều lần cho cùng kết quả):
- Chỉ giữ event ảnh hưởng cách dùng API: lifecycle (active/deprecated/removed), thay đổi tham số
  và default_changed. Bỏ implementation/annotation/đường dẫn/class_bases/... và event bề mặt
  (declared_method_*, declared_methods_changed, public_binding_changed).
- Bỏ event "signature collapse" của wrapper KHÔNG đổi cách dùng: chữ ký đổi giữa dạng che (chỉ có
  *args/**kwargs) và dạng thật, nhưng wrapper chỉ chuyển tiếp nguyên vẹn (thêm cảnh báo, np.deprecate,
  alias, lớp con gọi super().__init__(*args, **kwargs)). `api_states` giữ nguyên chữ ký đúng như source
  (kể cả `(*args, **kwargs)`); chỉ event bị bỏ. Wrapper ĐỔI cách dùng (xem USAGE_CHANGING_FLIPS) giữ event.
- `__init__` đổi sang `**kwargs: Unpack[X]` (không phải wrapper): nếu mọi tham số cũ đều là khóa của
  TypedDict X (đọc từ source Git của version đó) thì gộp các event parameter_removed/added... của
  API đó ở milestone ấy thành 1 event `positional_to_keyword_only`; nếu không thì giữ event gốc.
- Bỏ `default_changed` không đổi hành vi khi không truyền tham số: cùng giá trị khác cách viết
  (1/1.0, 0/False, alias trong DEFAULT_ALIASES) hoặc default mới là sentinel (SENTINEL_DEFAULTS).
- Bỏ chữ ký stub `@overload` (default `...`) khỏi `api_states`; nếu chỉ có stub thì lấy chữ ký milestone
  trước cùng tên tham số và bỏ event chữ ký của API đó ở milestone ấy (pandas Styler.to_html 1.5.0/2.0.0).
- `introduced` đổi tên thành `active`. Mọi API có mặt ở milestone đầu tiên đều có một event `active`.
- Milestone không còn event nào bị bỏ; `compared_to_version` tính lại theo milestone còn lại.

Đây là "bước 6b": chạy sau bước 6 và sau mỗi lần ghép lại output bước 6. Quy tắc `Unpack[X]` hiện
chỉ phát sinh ở transformers (ImageProcessor, 5.4.0); chưa xử lý ở bước 5 vì sẽ buộc chạy lại bước 5
và 6 (có gọi LLM).

Dùng:
    python clean_migration_evolution.py [--library numpy] [--output-dir DIR] [--dry-run]
Mặc định ghi đè data/{library}/migration_evolution.json.
"""
import argparse
import ast
import collections
import functools
import json
import os
import re
import sys

from source_evolution_rules import git

ROOT = os.path.dirname(os.path.abspath(__file__))

LIBRARIES = ["numpy", "pandas", "pytorch", "scikit-learn", "scipy", "seaborn", "tensorflow", "transformers"]
LIFECYCLE = {"introduced", "active", "deprecated", "removed"}
SIGNATURE = {"parameter_added", "parameter_removed", "parameter_rename", "parameter_order_changed",
             "parameter_kind_changed", "call_syntax_changed"}
KEEP_TYPES = LIFECYCLE | SIGNATURE | {"default_changed", "positional_to_keyword_only"}
# Thay đổi nội bộ hoặc bề mặt class: không đưa vào đường tiến hóa.
DROP_TYPES = {"implementation_changed", "declared_method_implementation_changed", "parameter_annotation_changed",
              "return_annotation_changed", "declared_method_return_annotation_changed",
              "assignment_expression_changed", "assignment_targets_changed", "class_bases_changed",
              "source_path_changed", "error_message_changed", "definition_kind_changed",
              "declared_method_added", "declared_method_removed", "declared_methods_changed",
              "public_binding_changed"}
COLLAPSE_TYPES = SIGNATURE | {"default_changed"}
PRESENT = {"active", "deprecated"}

# Chỗ chữ ký đổi giữa dạng che và dạng thật mà CÓ đổi cách dùng (đã đọc code wrapper từng chỗ).
# Mọi chỗ khác (np.deprecate, `return f(*args, **kwargs)`, lớp con FeatureExtractor gọi
# super().__init__(*args, **kwargs), shim factorplot) là chuyển tiếp nguyên vẹn nên bị bỏ.
USAGE_CHANGING_FLIPS = {
    # transpose(self) -> (self, *args, **kwargs): bắt đầu nhận keyword (copy=...) rồi ->
    # (self, *args, copy=False): chỉ còn copy.
    ("pandas.DataFrame.transpose", "0.18.1"), ("pandas.DataFrame.transpose", "1.0.0"),
    # render(self, **kwargs) -> render(self, sparse_index=None, sparse_columns=None, **kwargs).
    ("pandas.io.formats.style.Styler.render", "1.3.0"),
    # chain_matmul(*matrices) thật sự là varargs, không phải wrapper; 1.9.0 thêm out=None.
    ("torch.chain_matmul", "1.9.0"),
}

# Default kiểu "không truyền" (sentinel): hành vi khi không truyền tham số giữ nguyên, thường chỉ để
# cảnh báo khi người dùng truyền tham số sắp bỏ. Ví dụ numpy keepdims=np._NoValue (1.11.2), pandas
# downcast=lib.no_default (2.1.0), scipy even=_NoValue (1.12.0), sklearn verbose="deprecated" (1.1.0),
# seaborn ci="deprecated" (0.12.0) / ci=deprecated (0.13.0).
SENTINEL_DEFAULTS = {"np._NoValue", "_NoValue", "lib.no_default", "'deprecated'", '"deprecated"', "deprecated"}
# Cùng một giá trị, chỉ khác cách viết (đã đọc source từng chỗ) -> dạng chuẩn.
DEFAULT_ALIASES = {
    # transformers image_utils: PILImageResampling = PIL.Image.Resampling (hoặc PIL.Image).
    **{f"{prefix}.{name}": f"PIL.Image.{name}" for prefix in ("Image", "PILImageResampling")
       for name in ("NEAREST", "BILINEAR", "BICUBIC", "LANCZOS", "BOX", "HAMMING")},
    # transformers: ExplicitEnum(str, Enum), AnnotionFormat.X = AnnotationFormat.X.value = "coco_detection".
    "AnnotionFormat.COCO_DETECTION": "'coco_detection'", "AnnotationFormat.COCO_DETECTION": "'coco_detection'",
    # tensorflow cross_device_ops: CollectiveCommunication = collective_util.CommunicationImplementation.
    "cross_device_ops_lib.CollectiveCommunication.AUTO": "collective_util.CommunicationImplementation.AUTO",
    # seaborn 0.12: estimator="mean" qua pandas agg, giống np.mean trên dữ liệu đã bỏ NaN.
    "np.mean": "'mean'",
}


def is_overload_stub(signature):
    """Chữ ký lấy từ stub `@overload` (default ghi là `...`)."""
    return re.search(r"=\s*\.\.\.\s*[,)]", signature) is not None


def same_default(old, new):
    """True nếu default cũ/mới cùng giá trị (1 và 1.0, 0 và False, alias) hoặc mới là sentinel."""
    if new in SENTINEL_DEFAULTS:
        return True
    if old is None or new is None:  # không có default <-> có default: đổi thật
        return False
    old, new = DEFAULT_ALIASES.get(old, old), DEFAULT_ALIASES.get(new, new)
    if old == new:
        return True
    try:
        return ast.literal_eval(old) == ast.literal_eval(new)
    except (ValueError, SyntaxError):
        return False


def parameter_defaults(state, library, version, hint_path):
    """{tên tham số: {default}} của mọi chữ ký của state (kể cả self, *args, **kwargs; default None nếu
    bắt buộc). Chữ ký `**kwargs: Unpack[X]` thêm các khóa của TypedDict X (đọc source Git). None nếu
    không xác định (API không gọi được, không có chữ ký, chỉ có *args/**kwargs, parse lỗi)."""
    if not state or state["status"] not in PRESENT or not state.get("signatures"):
        return None
    typed = typed_kwargs_name(state)
    if is_opaque(state) and not typed:
        return None
    out = collections.defaultdict(set)
    for sig in state["signatures"]:
        try:
            args = ast.parse("def f" + sig[sig.index("("):] + ":\n pass").body[0].args
        except Exception:
            return None
        positional = args.posonlyargs + args.args
        defaults = [None] * (len(positional) - len(args.defaults)) + [ast.unparse(d) for d in args.defaults]
        for arg, default in zip(positional, defaults):
            out[arg.arg].add(default)
        for arg, default in zip(args.kwonlyargs, args.kw_defaults):
            out[arg.arg].add(ast.unparse(default) if default else None)
        for arg in (args.vararg, args.kwarg):
            if arg:
                out[arg.arg].add(None)
    if typed:
        sha = version_shas(library).get(version)
        fields = typed_dict_fields(library, sha, typed, hint_path) if sha else None
        if fields is None:
            return None
        for field in fields:
            out[field].add("<TypedDict>")
    return out


def parameter_event_matches(library, change, previous, milestone):
    """False nếu event tham số không khớp chữ ký của chính API ở milestone trước/sau, tức tham số
    thuộc method khác của class (`preprocess`, `post_process_*`, `fit`, `__call__`); True nếu khớp
    hoặc không kiểm được."""
    hint = next((e["path"] for e in change["source_evidence"] if e.get("path")), None)
    api = change["api"]
    old = parameter_defaults(state_of(previous, api), library, previous["version"], hint)
    new = parameter_defaults(state_of(milestone, api), library, milestone["version"], hint)
    if old is None or new is None:
        return True
    p, kind = change["parameter"], change["type"]
    if kind == "parameter_added":
        return p in new and p not in old
    if kind == "parameter_removed":
        return p in old and p not in new
    if kind == "default_changed":
        return p in old and p in new and old[p] != new[p]
    if kind == "parameter_rename":
        return change["old_value"] in old and change["new_value"] in new
    return True


def drop_overload_stubs(milestones):
    """Bỏ chữ ký stub `@overload` khỏi api_states. Nếu chỉ còn stub (không có hàm thật) thì lấy chữ ký
    của milestone trước khi cùng tên tham số. Trả về {(version, api)} đã thay chữ ký: mọi event chữ ký
    của API đó ở milestone ấy là so với stub nên bị bỏ."""
    replaced, last = set(), {}
    fixed = []
    for milestone in milestones:
        states = []
        for state in milestone["api_states"]:
            signatures = state.get("signatures") or []
            real = [s for s in signatures if not is_overload_stub(s)]
            if real != signatures:
                if real:
                    state = {**state, "signatures": real}
                else:
                    previous = last.get(state["name"])
                    names = {tuple((parse_signature(s) or ([],))[0]) for s in signatures}
                    if previous and names == {tuple((parse_signature(s) or ([],))[0]) for s in previous}:
                        state = {**state, "signatures": previous}
                        replaced.add((milestone["version"], state["name"]))
            if state["status"] in PRESENT and state.get("signatures"):
                last[state["name"]] = state["signatures"]
            states.append(state)
        fixed.append({**milestone, "api_states": states})
    return fixed, replaced


def parse_signature(sig):
    """(danh sách tên tham số trừ self, có *args/**kwargs) hoặc None nếu không phân tích được."""
    try:
        body = sig[sig.index("("):]
        args = ast.parse("def f" + body + ":\n pass").body[0].args
    except Exception:
        return None
    names = [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs if a.arg != "self"]
    return names, bool(args.vararg or args.kwarg)


def state_of(milestone, api):
    if milestone is None:
        return None
    for state in milestone["api_states"]:
        if state["name"] == api:
            return state
    return None


def is_opaque(state):
    """True nếu chữ ký chỉ gồm *args/**kwargs; False nếu có tham số có tên; None nếu không xác định."""
    if not state or state["status"] not in PRESENT:
        return None
    signatures = state.get("signatures") or []
    if not signatures:
        return None
    parsed = [parse_signature(s) for s in signatures]
    if any(p is None for p in parsed):
        return None
    return all(not names and star for names, star in parsed)


def typed_kwargs_name(state):
    """Tên TypedDict X nếu chữ ký là `**kwargs: Unpack[X]`, ngược lại None."""
    for sig in (state or {}).get("signatures") or []:
        match = re.search(r"\*\*\w+\s*:\s*Unpack\[([\w.]+)\]", sig)
        if match:
            return match.group(1).split(".")[-1]
    return None


@functools.lru_cache(maxsize=None)
def version_shas(library):
    with open(os.path.join(ROOT, "data", "pypi_versions_with_github_diy.json"), encoding="utf-8") as f:
        return {r["version"]: r["commit_sha"] for r in json.load(f) if r["library"] == library}


def source_git(library, *args):
    """stdout của `git <args>` trong cache/{library}/source, None nếu git lỗi."""
    done = git(os.path.join(ROOT, "cache", library, "source"), *args, check=False)
    return done.stdout if done.returncode == 0 else None


@functools.lru_cache(maxsize=None)
def class_in_file(library, sha, path, name):
    """Nút ClassDef của `name` trong file `path` tại commit, None nếu không có hoặc không parse được."""
    try:
        tree = ast.parse(source_git(library, "show", sha + ":" + path) or "")
    except SyntaxError:
        return None
    return next((n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == name), None)


@functools.lru_cache(maxsize=None)
def top_level_files_defining(library, sha, name):
    """File cấp trên cùng của package khai báo `class name(` (chỉ transformers)."""
    if library != "transformers":
        return ()
    found = source_git(library, "grep", "-l", "-E", r"^class " + re.escape(name) + r"\(", sha, "--",
                       ":(glob)src/transformers/*.py")
    return tuple(line.split(":", 1)[1] for line in (found or "").splitlines())


def class_node(library, sha, name, hint_path):
    """Nút ClassDef của `name`: thử file gợi ý trước, rồi các file cấp trên cùng của package."""
    node = class_in_file(library, sha, hint_path, name) if hint_path else None
    if node is not None:
        return node, hint_path
    for path in top_level_files_defining(library, sha, name):
        node = class_in_file(library, sha, path, name)
        if node is not None:
            return node, path
    return None, None


@functools.lru_cache(maxsize=None)
def typed_dict_fields(library, sha, name, hint_path=None):
    """Các khóa của TypedDict `name` (kể cả lớp cha) tại commit; None nếu không phân giải được."""
    node, path = class_node(library, sha, name, hint_path)
    if node is None:
        return None
    fields = {stmt.target.id for stmt in node.body
              if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name)}
    for base in node.bases:
        base_name = base.id if isinstance(base, ast.Name) else base.attr if isinstance(base, ast.Attribute) else None
        if base_name in ("TypedDict", "Generic", "object", "dict"):
            continue
        inherited = typed_dict_fields(library, sha, base_name, path) if base_name else None
        if inherited is None:
            return None
        fields |= inherited
    return frozenset(fields)


def positional_to_keyword_only(library, version, previous_state, state, hint_path):
    """Danh sách tham số cũ nếu API giờ chỉ còn `**kwargs: Unpack[X]` và mọi tham số cũ đều là khóa
    của X (vẫn gọi được bằng keyword, chỉ mất truyền theo vị trí); ngược lại None."""
    name = typed_kwargs_name(state)
    sha = version_shas(library).get(version)
    if not name or not sha or not previous_state:
        return None
    old = []
    for sig in previous_state.get("signatures") or []:
        parsed = parse_signature(sig)
        if parsed is None:
            return None
        old += [n for n in parsed[0] if n not in old]
    fields = typed_dict_fields(library, sha, name, hint_path)
    if not old or fields is None or not set(old) <= fields:
        return None
    return old


def clean_mapping(mapping, stats):
    milestones, stub_replaced = drop_overload_stubs(mapping["milestones"])
    kept = []
    previous = None
    for index, milestone in enumerate(milestones):
        changes = []
        merged = {}  # api -> tham số cũ (hoặc None) của event positional_to_keyword_only đã tính ở milestone này
        for change in milestone["changes"]:
            kind = change["type"]
            if kind in DROP_TYPES:
                stats["dropped_" + ("surface" if kind.startswith(("declared_method", "public_binding")) else "internal")] += 1
                continue
            if kind not in KEEP_TYPES:
                raise ValueError(f"loại event chưa phân loại: {kind} (mapping {mapping['mapping_id']})")
            if kind in COLLAPSE_TYPES and (milestone["version"], change["api"]) in stub_replaced:
                stats["dropped_overload_stub"] += 1
                continue
            if kind == "default_changed" and same_default(change["old_value"], change["new_value"]):
                stats["dropped_same_default"] += 1
                continue
            if kind in COLLAPSE_TYPES:
                api = change["api"]
                before_state, state = state_of(previous, api), state_of(milestone, api)
                before, after = is_opaque(before_state), is_opaque(state)
                if before is not None and after is not None and before != after:
                    if typed_kwargs_name(state):
                        if api not in merged:
                            merged[api] = positional_to_keyword_only(
                                mapping["library"], milestone["version"], before_state, state,
                                next((e["path"] for e in change["source_evidence"] if e.get("path")), None))
                            if merged[api]:
                                changes.append({
                                    "api": api, "type": "positional_to_keyword_only", "parameter": None,
                                    "old_value": json.dumps(merged[api]),
                                    "new_value": "**kwargs: Unpack[%s]" % typed_kwargs_name(state),
                                    "from_version": change["from_version"], "source": None, "replace_to": None,
                                    "source_evidence": change["source_evidence"]})
                                stats["merged_positional_to_keyword_only"] += 1
                        if merged[api]:
                            stats["dropped_collapse"] += 1
                            continue
                    elif (api, milestone["version"]) not in USAGE_CHANGING_FLIPS:
                        stats["dropped_collapse"] += 1
                        continue
            # Sau khi gộp positional_to_keyword_only (các event đó so với chữ ký che nên không kiểm ở đây).
            if previous is not None and not parameter_event_matches(mapping["library"], change, previous, milestone):
                stats["dropped_method_parameter"] += 1
                continue
            change = dict(change)
            if kind == "introduced":
                change["type"] = "active"
                stats["renamed_introduced"] += 1
            changes.append(change)
        # API chuyển từ không gọi được sang gọi được mà chưa có event active: ghi active
        # (milestone đầu tiên: API có sẵn ngay từ baseline).
        have = {c["api"] for c in changes if c["type"] == "active"}
        added = []
        for state in milestone["api_states"]:
            if state["status"] not in PRESENT or state["name"] in have:
                continue
            before = state_of(previous, state["name"])
            if before is not None and before["status"] in PRESENT:
                continue
            added.append({
                "api": state["name"], "type": "active", "parameter": None,
                "old_value": before["status"] if before else None, "new_value": "present",
                "from_version": previous["version"] if previous else None,
                "source": f"data/{mapping['library']}/api_source_tracks.json",
                "replace_to": None, "source_evidence": [],
            })
            stats["baseline_active_added" if index == 0 else "transition_active_added"] += 1
        changes = added + changes
        previous = milestone
        if changes:
            kept.append({"version": milestone["version"], "api_states": milestone["api_states"], "changes": changes})
    cleaned = {**mapping, "milestones": [
        {"version": k["version"],
         "compared_to_version": kept[i - 1]["version"] if i else None,
         "api_states": k["api_states"], "changes": k["changes"]}
        for i, k in enumerate(kept)
    ]}
    stats["milestones_before"] += len(milestones)
    stats["milestones_after"] += len(kept)
    stats["events_after"] += sum(len(k["changes"]) for k in kept)
    return cleaned


def dump(data, crlf):
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    return (text.replace("\n", "\r\n") if crlf else text).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--library", choices=LIBRARIES)
    parser.add_argument("--output-dir", help="ghi vào {dir}/{library}/migration_evolution.json thay vì ghi đè")
    parser.add_argument("--dry-run", action="store_true", help="chỉ in thống kê")
    args = parser.parse_args()
    total = collections.Counter()
    for library in [args.library] if args.library else LIBRARIES:
        path = os.path.join("data", library, "migration_evolution.json")
        with open(path, "rb") as f:
            raw = f.read()
        data = json.loads(raw.decode("utf-8"))
        stats = collections.Counter()
        cleaned = [clean_mapping(m, stats) for m in data]
        print(library, dict(stats))
        total.update(stats)
        if args.dry_run:
            continue
        target = os.path.join(args.output_dir, library, "migration_evolution.json") if args.output_dir else path
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "wb") as f:
            f.write(dump(cleaned, b"\r\n" in raw))
    print("TOTAL", dict(total))


if __name__ == "__main__":
    sys.exit(main())
