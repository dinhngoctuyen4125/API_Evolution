# Đường tiến hóa của 145 cặp API

Mỗi cột là một mốc version trong đường tiến hóa. Mỗi số là lượng mẫu U/O ứng với cặp API và version đó, theo `U_icse.json` và `O_icse.json`. Đường tiến hóa là bản đã làm sạch bằng `clean_migration_evolution.py` (chỉ giữ mốc có thay đổi ảnh hưởng cách dùng).

numpy.alltrue → numpy.all

| Version | 1.0 | 1.0.4 | 1.7.0 | 1.11.2 | 1.20.0 | 1.25.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 1687 | 1687 | 1694 | 1694 | 1695 | 1695 | 1695 |
| O | 314 | 314 | 316 | 316 | 316 | 316 | 0 |

numpy.cumproduct → numpy.cumprod

| Version | 1.0 | 1.0.4 | 1.25.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 85 | 85 | 85 | 85 |
| O | 33 | 33 | 33 | 0 |

numpy.product → numpy.prod

| Version | 1.0 | 1.0.4 | 1.7.0 | 1.11.2 | 1.15.0 | 1.17.0 | 1.25.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 1193 | 1193 | 1202 | 1202 | 1206 | 1208 | 1208 | 1208 |
| O | 218 | 218 | 218 | 218 | 218 | 218 | 218 | 0 |

pandas.DataFrame.applymap → pandas.DataFrame.map

| Version | 0.3.0 | 1.2.0 | 1.3.0 | 2.1.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 3 | 3 |
| O | 21 | 22 | 22 | 22 | 0 |

pandas.DataFrame.first → pandas.DataFrame.loc

| Version | 0.8.0 | 0.11.0 | 0.18.1 | 2.1.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 7 | 7 | 7 |
| O | 3 | 3 | 3 | 3 | 0 |

pandas.DataFrame.iteritems → pandas.DataFrame.items

| Version | 0.3.0 | 0.21.0 | 1.5.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 9 | 9 | 9 |
| O | 2 | 2 | 2 | 0 |

pandas.DataFrame.last → pandas.DataFrame.loc

| Version | 0.8.0 | 0.11.0 | 0.18.1 | 2.1.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 7 | 7 | 7 |
| O | 3 | 3 | 3 | 3 | 0 |

pandas.DataFrame.pad → pandas.DataFrame.ffill

| Version | 0.10.0 | 0.13.0 | 0.16.0 | 1.1.0 | 2.0.0 | 2.1.0 | 2.2.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| O | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 0 |

pandas.DataFrame.select → pandas.DataFrame.loc

| Version | 0.4.0 | 0.11.0 | 0.18.1 | 0.21.0 | 0.25.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 7 | 7 | 7 |
| O | 4 | 4 | 4 | 4 | 0 |

pandas.DataFrame.swapaxes → pandas.DataFrame.transpose

| Version | 0.4.0 | 0.8.0 | 0.13.0 | 0.18.1 | 1.0.0 | 2.0.0 | 2.1.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 16 | 16 | 16 | 18 | 18 | 18 | 18 | 18 |
| O | 0 | 6 | 7 | 7 | 7 | 7 | 7 | 0 |

pandas.Series.iteritems → pandas.Series.items

| Version | 0.4.3 | 0.7.0 | 0.10.1 | 0.21.0 | 1.5.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 7 | 7 | 7 |
| O | 6 | 6 | 6 | 6 | 6 | 0 |

pandas.Series.pad → pandas.Series.ffill

| Version | 0.10.0 | 0.13.0 | 0.16.0 | 1.1.0 | 2.0.0 | 2.1.0 | 2.2.0 | 3.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| O | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 0 |

pandas.io.formats.style.Styler.render → pandas.io.formats.style.Styler.to_html

| Version | 0.20.0 | 1.3.0 | 1.4.0 | 1.5.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 10 | 10 | 10 | 10 |
| O | 17 | 17 | 17 | 17 | 0 |

torch.btriunpack → torch.lu_unpack

| Version | 0.4.1 | 1.1.0 | 1.2.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 34 | 34 |
| O | 6 | 6 | 0 |

torch.chain_matmul → torch.linalg.multi_dot

| Version | 1.0.0 | 1.9.0 |
| :-----: | :---: | :---: |
| U | 0 | 77 |
| O | 58 | 58 |

torch.cholesky → torch.linalg.cholesky

| Version | 1.8.0 | 1.9.0 | 1.10.0 | 2.14.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 438 | 438 | 469 | 469 |
| O | 278 | 278 | 278 | 278 |

torch.eig → torch.linalg.eig

| Version | 1.8.0 | 1.9.0 | 1.13.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 147 | 147 |
| O | 116 | 116 | 112 |

torch.lstsq → torch.linalg.lstsq

| Version | 1.8.0 | 1.9.0 | 1.13.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 145 | 145 |
| O | 38 | 38 | 38 |

torch.lu → torch.linalg.lu_factor

| Version | 1.1.0 | 1.11.0 | 1.12.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 20 | 20 |
| O | 48 | 48 | 48 |

torch.lu_solve → torch.linalg.lu_solve

| Version | 1.8.0 | 1.13.0 |
| :-----: | :---: | :---: |
| U | 0 | 11 |
| O | 12 | 12 |

torch.matrix_rank → torch.linalg.matrix_rank

| Version | 1.8.0 | 1.9.0 | 1.11.0 |
| :-----: | :---: | :---: | :---: |
| U | 42 | 41 | 49 |
| O | 24 | 24 | 24 |

torch.nn.functional.upsample → torch.nn.functional.interpolate

| Version | 0.4.1 | 1.5.0 | 1.11.0 |
| :-----: | :---: | :---: | :---: |
| U | 1209 | 1252 | 1283 |
| O | 167 | 167 | 167 |

torch.nn.functional.upsample_bilinear → torch.nn.functional.interpolate

| Version | 0.4.1 | 1.5.0 | 1.11.0 |
| :-----: | :---: | :---: | :---: |
| U | 1209 | 1252 | 1283 |
| O | 217 | 217 | 217 |

torch.nn.functional.upsample_nearest → torch.nn.functional.interpolate

| Version | 0.4.1 | 1.5.0 | 1.11.0 |
| :-----: | :---: | :---: | :---: |
| U | 1209 | 1252 | 1283 |
| O | 52 | 52 | 52 |

torch.nn.modules.module.register_module_backward_hook → torch.nn.modules.module.register_module_full_backward_hook

| Version | 1.6.0 | 1.8.0 |
| :-----: | :---: | :---: |
| U | 0 | 1 |
| O | 9 | 9 |

torch.nn.utils.stateless.functional_call → torch.func.functional_call

| Version | 1.12.0 | 2.0.0 | 2.6.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 51 | 51 |
| O | 9 | 10 | 10 |

torch.nn.utils.weight_norm → torch.nn.utils.parametrizations.weight_norm

| Version | 0.4.1 | 2.1.0 | 2.2.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 29 | 29 |
| O | 470 | 470 | 470 |

torch.norm → torch.linalg.norm

| Version | 1.0.0 | 1.1.0 | 1.7.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 0 | 821 |
| O | 1273 | 1278 | 1278 |

torch.qr → torch.linalg.qr

| Version | 1.8.0 | 1.9.0 | 1.12.0 | 2.14.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 254 | 254 | 254 | 254 |
| O | 164 | 164 | 164 | 164 |

torch.solve → torch.linalg.solve

| Version | 1.8.0 | 1.9.0 | 1.12.0 | 1.13.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 430 | 430 | 430 | 436 |
| O | 115 | 115 | 117 | 117 |

torch.svd → torch.linalg.svd

| Version | 1.8.0 | 1.9.0 | 1.11.0 | 1.13.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 409 | 405 | 405 | 414 |
| O | 418 | 418 | 418 | 418 |

torch.symeig → torch.linalg.eigh

| Version | 1.8.0 | 1.9.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 406 | 405 | 405 |
| O | 400 | 400 | 400 |

torch.testing.assert_allclose → torch.testing.assert_close

| Version | 0.4.1 | 1.6.0 | 1.9.0 | 1.10.0 | 1.11.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 1574 | 1574 | 1574 |
| O | 714 | 716 | 716 | 716 | 716 |

torch.triangular_solve → torch.linalg.solve_triangular

| Version | 1.8.0 | 1.11.0 |
| :-----: | :---: | :---: |
| U | 0 | 125 |
| O | 123 | 125 |

sklearn.datasets.fetch_mldata → sklearn.datasets.fetch_openml

| Version | 0.9 | 0.20.0 | 0.22 | 0.23.0 | 0.24.0 | 1.1.0 | 1.2.0 | 1.3.0 | 1.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 15 | 86 | 86 | 86 | 86 | 92 | 92 | 92 |
| O | 13 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

sklearn.metrics.jaccard_similarity_score → sklearn.metrics.jaccard_score

| Version | 0.14 | 0.16.0 | 0.21.0 | 0.23.0 | 0.24.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 34 | 34 | 34 |
| O | 7 | 8 | 8 | 0 | 0 |

sklearn.mixture.GMM → sklearn.mixture.GaussianMixture

| Version | 0.9 | 0.10 | 0.11 | 0.13 | 0.16.0 | 0.17 | 0.18 | 0.20.0 | 0.23.0 | 1.8.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 0 | 0 | 0 | 684 | 684 | 683 | 683 |
| O | 40 | 40 | 101 | 101 | 102 | 104 | 104 | 0 | 0 | 0 |

sklearn.preprocessing.Imputer → sklearn.impute.SimpleImputer

| Version | 0.14 | 0.20.0 | 0.21.0 | 0.22 | 0.23.0 | 1.1.0 | 1.2.0 | 1.3.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 621 | 639 | 639 | 638 | 638 | 645 | 639 |
| O | 119 | 119 | 119 | 0 | 0 | 0 | 0 | 0 |

scipy.integrate.cumtrapz → scipy.integrate.cumulative_trapezoid

| Version | 0.12.0 | 1.6.0 | 1.12.0 | 1.14.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 35 | 35 | 35 |
| O | 169 | 169 | 169 | 0 |

scipy.integrate.simps → scipy.integrate.simpson

| Version | 0.12.0 | 1.6.0 | 1.7.0 | 1.11.0 | 1.12.0 | 1.14.0 | 1.15.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 32 | 32 | 32 | 21 | 20 | 30 |
| O | 169 | 169 | 169 | 169 | 169 | 0 | 0 |

scipy.integrate.trapz → scipy.integrate.trapezoid

| Version | 1.3.0 | 1.6.0 | 1.12.0 | 1.14.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 27 | 27 | 27 |
| O | 156 | 156 | 156 | 0 |

scipy.interpolate.interp2d → scipy.interpolate.bisplev

| Version | 0.12.0 | 0.15.0 | 1.10.0 |
| :-----: | :---: | :---: | :---: |
| U | 13 | 13 | 13 |
| O | 149 | 149 | 149 |

scipy.linalg.pinv2 → scipy.linalg.pinv

| Version | 0.12.0 | 1.7.0 | 1.9.0 | 1.12.0 | 1.14.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 101 | 102 | 102 | 101 | 98 |
| O | 14 | 14 | 0 | 0 | 0 |

scipy.misc.comb → scipy.special.comb

| Version | 0.12.0 | 0.14.0 | 1.0.0 | 1.3.0 | 1.9.0 | 1.11.0 | 1.12.0 | 1.14.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 206 | 206 | 206 | 209 | 209 | 207 | 204 |
| O | 58 | 58 | 58 | 0 | 0 | 0 | 0 | 0 |

scipy.misc.face → scipy.datasets.face

| Version | 0.12.0 | 1.10.0 | 1.15.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 12 | 12 |
| O | 34 | 34 | 0 |

scipy.misc.factorial → scipy.special.factorial

| Version | 0.12.0 | 0.14.0 | 1.0.0 | 1.3.0 | 1.15.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 86 | 86 | 86 | 86 |
| O | 26 | 26 | 26 | 0 | 0 |

scipy.misc.factorial2 → scipy.special.factorial2

| Version | 0.12.0 | 0.14.0 | 1.0.0 | 1.3.0 | 1.15.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 19 | 19 | 19 | 19 |
| O | 8 | 8 | 8 | 0 | 0 |

scipy.misc.logsumexp → scipy.special.logsumexp

| Version | 0.12.0 | 0.15.0 | 0.17.0 | 0.19.0 | 1.0.0 | 1.3.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 368 | 368 | 368 |
| O | 73 | 76 | 78 | 78 | 78 | 0 |

scipy.signal.hanning → scipy.signal.windows.hann

| Version | 0.9.0 | 1.1.0 | 1.9.0 | 1.16.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 43 | 43 | 43 | 43 |
| O | 40 | 40 | 0 | 0 |

scipy.special.errprint → scipy.special.seterr

| Version | 0.12.0 | 0.19.0 | 1.2.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 3 | 3 |
| O | 10 | 10 | 0 |

scipy.special.sph_jn → scipy.special.spherical_jn

| Version | 0.12.0 | 0.18.0 | 1.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 48 | 48 |
| O | 16 | 16 | 0 |

scipy.special.sph_yn → scipy.special.spherical_yn

| Version | 0.12.0 | 0.18.0 | 1.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 17 | 17 |
| O | 7 | 7 | 0 |

scipy.stats.betai → scipy.special.betainc

| Version | 0.12.0 | 0.17.0 | 1.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 56 | 56 | 56 |
| O | 7 | 7 | 0 |

scipy.stats.chisqprob → scipy.stats.chi2.sf

| Version | 0.6.0 | 0.17.0 | 1.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 40 | 40 | 40 |
| O | 24 | 24 | 0 |

scipy.stats.itemfreq → scipy.stats.binned_statistic

| Version | 0.11.0 | 1.9.0 |
| :-----: | :---: | :---: |
| U | 81 | 81 |
| O | 14 | 0 |

scipy.stats.rvs_ratio_uniforms → scipy.stats.sampling.RatioUniforms

| Version | 1.2.0 | 1.12.0 | 1.15.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 5 | 5 |
| O | 4 | 4 | 0 |

seaborn.despine → seaborn.utils.despine

| Version | 0.2.0 | 0.3 | 0.4.0 |
| :-----: | :---: | :---: | :---: |
| U | 5 | 9 | 12 |
| O | 461 | 482 | 570 |

seaborn.factorplot → seaborn.catplot

| Version | 0.3 | 0.6.0 | 0.9.0 | 0.9.1 | 0.11.0 | 0.12.0 | 0.13.0 | 0.13.1 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 584 | 584 | 575 | 590 | 590 | 590 |
| O | 143 | 186 | 186 | 186 | 186 | 0 | 0 | 0 |

seaborn.tsplot → seaborn.lineplot

| Version | 0.1 | 0.2.0 | 0.8 | 0.9.0 | 0.9.1 | 0.10.0 | 0.11.0 | 0.12.0 | 0.13.1 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 707 | 707 | 707 | 656 | 674 | 674 |
| O | 23 | 148 | 148 | 148 | 148 | 0 | 0 | 0 | 0 |

tensorflow.Print → tensorflow.print

| Version | 0.12.0 | 1.9.0 | 1.10.0 | 1.12.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 34 | 0 | 78 | 78 |
| O | 65 | 65 | 65 | 65 | 0 |

tensorflow.all_variables → tensorflow.global_variables

| Version | 0.12.0 | 1.4.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 255 | 271 | 271 | 0 |
| O | 7 | 7 | 7 | 0 |

tensorflow.arg_max → tensorflow.math.argmax

| Version | 1.3.0 | 1.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 20 | 20 | 20 |
| O | 6 | 6 | 6 | 0 |

tensorflow.arg_min → tensorflow.math.argmin

| Version | 1.3.0 | 1.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 6 | 6 | 6 |
| O | 2 | 2 | 2 | 0 |

tensorflow.compat.v1.Print → tensorflow.print

| Version | 1.9.0 | 1.10.0 | 1.11.0 | 1.12.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 34 | 0 | 0 | 78 |
| O | 0 | 0 | 21 | 21 |

tensorflow.compat.v1.all_variables → tensorflow.global_variables

| Version | 0.12.0 | 1.4.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 255 | 271 | 271 | 0 |
| O | 0 | 0 | 23 | 23 |

tensorflow.compat.v1.arg_max → tensorflow.math.argmax

| Version | 1.11.0 | 1.12.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 20 | 20 |
| O | 6 | 6 | 6 |

tensorflow.compat.v1.arg_min → tensorflow.math.argmin

| Version | 1.11.0 | 1.12.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 6 | 6 |
| O | 0 | 0 | 0 |

tensorflow.compat.v1.div → tensorflow.divide

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 156 | 156 | 156 |
| O | 0 | 71 | 71 |

tensorflow.compat.v1.initialize_all_variables → tensorflow.global_variables_initializer

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 695 | 695 | 0 |
| O | 0 | 74 | 74 |

tensorflow.compat.v1.initializers.uniform_unit_scaling → tensorflow.initializers.variance_scaling

| Version | 1.4.0 | 1.10.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 2 | 2 | 2 | 0 |
| O | 0 | 0 | 0 | 0 |

tensorflow.compat.v1.metrics.auc → tensorflow.keras.metrics.AUC

| Version | 1.11.0 | 1.14.0 | 2.0.0 | 2.1.0 | 2.5.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 77 | 77 | 78 | 79 |
| O | 4 | 4 | 4 | 4 | 4 |

tensorflow.compat.v1.mixed_precision.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.4.0 |
| :-----: | :---: |
| U | 6 |
| O | 0 |

tensorflow.compat.v1.mixed_precision.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.4.0 |
| :-----: | :---: |
| U | 6 |
| O | 0 |

tensorflow.compat.v1.mixed_precision.experimental.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.1.0 | 2.4.0 |
| :-----: | :---: | :---: |
| U | 0 | 6 |
| O | 0 | 0 |

tensorflow.compat.v1.mixed_precision.experimental.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.1.0 | 2.4.0 |
| :-----: | :---: | :---: |
| U | 0 | 6 |
| O | 0 | 0 |

tensorflow.compat.v1.multinomial → tensorflow.random.categorical

| Version | 1.11.0 | 1.13.1 |
| :-----: | :---: | :---: |
| U | 0 | 17 |
| O | 34 | 34 |

tensorflow.compat.v1.random.multinomial → tensorflow.random.categorical

| Version | 1.12.0 | 1.13.1 |
| :-----: | :---: | :---: |
| U | 0 | 17 |
| O | 1 | 1 |

tensorflow.compat.v1.saved_model.load → tensorflow.saved_model.load

| Version | 1.12.0 | 2.0.0 | 2.3.0 |
| :-----: | :---: | :---: | :---: |
| U | 1 | 100 | 102 |
| O | 7 | 7 | 7 |

tensorflow.compat.v1.saved_model.loader.load → tensorflow.saved_model.load

| Version | 1.11.0 | 1.12.0 | 2.0.0 | 2.3.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 1 | 100 | 102 |
| O | 9 | 9 | 9 | 9 |

tensorflow.compat.v1.sparse_to_dense → tensorflow.sparse.to_dense

| Version | 1.11.0 | 1.12.0 | 1.15.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 37 | 37 | 37 |
| O | 12 | 12 | 12 | 12 |

tensorflow.compat.v1.substr → tensorflow.strings.substr

| Version | 1.10.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3 | 3 | 3 |
| O | 0 | 1 | 1 |

tensorflow.compat.v1.to_bfloat16 → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 4 | 4 |

tensorflow.compat.v1.to_complex128 → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 |

tensorflow.compat.v1.to_complex64 → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 |

tensorflow.compat.v1.to_double → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 |

tensorflow.compat.v1.to_float → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 438 | 438 |

tensorflow.compat.v1.to_int32 → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 221 | 221 |

tensorflow.compat.v1.to_int64 → tensorflow.cast

| Version | 0.12.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 39 | 39 |

tensorflow.compat.v1.train.experimental.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 1.14.0 | 2.4.0 |
| :-----: | :---: | :---: |
| U | 0 | 6 |
| O | 1 | 1 |

tensorflow.compat.v1.train.experimental.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 1.14.0 | 2.4.0 |
| :-----: | :---: | :---: |
| U | 0 | 6 |
| O | 0 | 0 |

tensorflow.compat.v1.uniform_unit_scaling_initializer → tensorflow.initializers.variance_scaling

| Version | 1.4.0 | 1.10.0 | 1.11.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 2 | 2 | 2 | 0 |
| O | 0 | 0 | 5 | 5 |

tensorflow.config.experimental_run_functions_eagerly → tensorflow.config.run_functions_eagerly

| Version | 1.14.0 | 2.3.0 |
| :-----: | :---: | :---: |
| U | 0 | 10 |
| O | 7 | 7 |

tensorflow.distribute.experimental.MultiWorkerMirroredStrategy → tensorflow.distribute.MultiWorkerMirroredStrategy

| Version | 1.14.0 | 2.1.0 | 2.3.0 | 2.4.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 3 |
| O | 11 | 11 | 11 | 11 |

tensorflow.div → tensorflow.divide

| Version | 0.12.0 | 1.0.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 156 | 156 | 156 |
| O | 45 | 45 | 0 |

tensorflow.initialize_all_variables → tensorflow.global_variables_initializer

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 695 | 695 | 0 |
| O | 46 | 46 | 0 |

tensorflow.initializers.uniform_unit_scaling → tensorflow.initializers.variance_scaling

| Version | 1.4.0 | 1.10.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 2 | 2 | 0 |
| O | 0 | 0 | 0 |

tensorflow.metrics.auc → tensorflow.keras.metrics.AUC

| Version | 1.0.0 | 1.4.0 | 1.14.0 | 2.0.0 | 2.1.0 | 2.5.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 77 | 77 | 78 | 79 |
| O | 12 | 13 | 13 | 0 | 0 | 0 |

tensorflow.mixed_precision.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.4.0 |
| :-----: | :---: |
| U | 6 |
| O | 0 |

tensorflow.mixed_precision.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.4.0 |
| :-----: | :---: |
| U | 6 |
| O | 0 |

tensorflow.mixed_precision.experimental.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.1.0 | 2.4.0 | 2.9.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 6 | 6 |
| O | 4 | 4 | 0 |

tensorflow.mixed_precision.experimental.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 2.1.0 | 2.4.0 | 2.9.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 6 | 6 |
| O | 0 | 0 | 0 |

tensorflow.multinomial → tensorflow.random.categorical

| Version | 0.12.0 | 1.5.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 17 | 17 |
| O | 15 | 16 | 16 | 0 |

tensorflow.random.multinomial → tensorflow.random.categorical

| Version | 1.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 17 | 17 |
| O | 0 | 0 | 0 |

tensorflow.saved_model.loader.load → tensorflow.saved_model.load

| Version | 1.0.0 | 1.10.0 | 1.12.0 | 1.13.1 | 2.0.0 | 2.3.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 1 | 1 | 100 | 102 |
| O | 20 | 20 | 20 | 20 | 0 | 0 |

tensorflow.sparse_to_dense → tensorflow.sparse.to_dense

| Version | 0.12.0 | 1.12.0 | 1.15.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 37 | 37 | 37 |
| O | 12 | 12 | 12 | 0 |

tensorflow.substr → tensorflow.strings.substr

| Version | 1.2.0 | 1.10.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 3 | 3 | 3 |
| O | 1 | 1 | 1 | 0 |

tensorflow.to_bfloat16 → tensorflow.cast

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 |

tensorflow.to_complex128 → tensorflow.cast

| Version | 0.12.0 | 1.7.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 | 0 |

tensorflow.to_complex64 → tensorflow.cast

| Version | 0.12.0 | 1.7.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 | 0 |

tensorflow.to_double → tensorflow.cast

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 0 | 0 | 0 |

tensorflow.to_float → tensorflow.cast

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 179 | 179 | 0 |

tensorflow.to_int32 → tensorflow.cast

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 64 | 64 | 0 |

tensorflow.to_int64 → tensorflow.cast

| Version | 0.12.0 | 1.13.1 | 2.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 3341 | 3341 | 3341 |
| O | 16 | 16 | 0 |

tensorflow.train.experimental.DynamicLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 1.14.0 | 2.4.0 | 2.9.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 6 | 6 |
| O | 0 | 0 | 0 |

tensorflow.train.experimental.FixedLossScale → tensorflow.keras.mixed_precision.LossScaleOptimizer

| Version | 1.14.0 | 2.4.0 | 2.9.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 6 | 6 |
| O | 0 | 0 | 0 |

tensorflow.uniform_unit_scaling_initializer → tensorflow.initializers.variance_scaling

| Version | 0.12.0 | 1.4.0 | 1.10.0 | 2.0.0 |
| :-----: | :---: | :---: | :---: | :---: |
| U | 0 | 2 | 2 | 0 |
| O | 6 | 6 | 6 | 0 |

transformers.BeitFeatureExtractor → transformers.BeitImageProcessor

| Version | 4.10.0 | 4.13.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.13.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 |
| O | 4 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 0 |

transformers.ConditionalDetrFeatureExtractor → transformers.ConditionalDetrImageProcessor

| Version | 4.23.0 | 4.25.1 | 4.30.0 | 4.32.0 | 4.37.0 | 4.38.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.13.0 | 5.18.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| O | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 0 | 0 |

transformers.ConvNextFeatureExtractor → transformers.ConvNextImageProcessor

| Version | 4.17.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 2 | 2 | 2 | 2 | 2 |
| O | 1 | 1 | 1 | 1 | 1 | 0 | 0 |

transformers.DPTFeatureExtractor → transformers.DPTImageProcessor

| Version | 4.18.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.36.0 | 4.37.0 | 4.44.0 | 4.49.0 | 5.0.0 | 5.4.0 | 5.13.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| O | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 0 |

transformers.DeformableDetrFeatureExtractor → transformers.DeformableDetrImageProcessor

| Version | 4.23.0 | 4.25.1 | 4.30.0 | 4.32.0 | 4.37.0 | 4.38.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.18.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| O | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 0 |

transformers.DetrFeatureExtractor → transformers.DetrImageProcessor

| Version | 4.7.0 | 4.12.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.37.0 | 4.38.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.13.0 | 5.18.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| O | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 0 | 0 | 0 | 0 |

transformers.DonutFeatureExtractor → transformers.DonutImageProcessor

| Version | 4.22.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 2 | 2 | 2 | 2 | 2 |
| O | 2 | 2 | 2 | 2 | 2 | 0 | 0 |

transformers.GLPNFeatureExtractor → transformers.GLPNImageProcessor

| Version | 4.18.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| O | 2 | 2 | 2 | 2 | 2 | 0 | 0 |

transformers.HubertForCTC.freeze_feature_extractor → transformers.HubertForCTC.freeze_feature_encoder

| Version | 4.7.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 2 | 2 | 0 |

transformers.LayoutLMv2FeatureExtractor → transformers.LayoutLMv2ImageProcessor

| Version | 4.10.0 | 4.13.0 | 4.22.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 0 | 6 | 6 | 6 | 6 | 6 |
| O | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 0 | 0 |

transformers.MaskFormerFeatureExtractor → transformers.MaskFormerImageProcessor

| Version | 4.17.0 | 4.18.0 | 4.23.0 | 4.24.0 | 4.25.1 | 4.26.0 | 4.31.0 | 4.32.0 | 4.42.0 | 4.54.0 | 5.0.0 | 5.4.0 | 5.13.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| O | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 0 |

transformers.MobileNetV1FeatureExtractor → transformers.MobileNetV1ImageProcessor

| Version | 4.25.1 | 4.32.0 | 4.35.0 | 4.36.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| O | 2 | 2 | 2 | 2 | 2 | 0 | 0 |

transformers.MobileViTFeatureExtractor → transformers.MobileViTImageProcessor

| Version | 4.21.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.35.0 | 4.36.0 | 4.37.0 | 4.44.0 | 4.54.0 | 5.0.0 | 5.4.0 | 5.13.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| O | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 0 |

transformers.OwlViTFeatureExtractor → transformers.OwlViTImageProcessor

| Version | 4.21.0 | 4.22.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.33.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| O | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 |

transformers.PerceiverFeatureExtractor → transformers.PerceiverImageProcessor

| Version | 4.13.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 3 | 3 | 3 | 3 | 3 |
| O | 7 | 7 | 7 | 7 | 7 | 0 | 0 |

transformers.PoolFormerFeatureExtractor → transformers.PoolFormerImageProcessor

| Version | 4.17.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 1 | 1 | 1 | 1 | 1 |
| O | 1 | 1 | 1 | 1 | 1 | 0 | 0 |

transformers.SEWDForCTC.freeze_feature_extractor → transformers.SEWDForCTC.freeze_feature_encoder

| Version | 4.12.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 1 | 1 | 0 |

transformers.SEWForCTC.freeze_feature_extractor → transformers.SEWForCTC.freeze_feature_encoder

| Version | 4.12.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 1 | 1 | 0 |

transformers.SEWForSequenceClassification.freeze_feature_extractor → transformers.SEWForCTC.freeze_feature_encoder

| Version | 4.12.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 0 | 0 | 0 |

transformers.SegformerFeatureExtractor → transformers.SegformerImageProcessor

| Version | 4.12.0 | 4.13.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.13.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 3 |
| O | 6 | 6 | 6 | 6 | 6 | 6 | 0 | 0 | 0 |

transformers.TFHubertForCTC.freeze_feature_extractor → transformers.TFHubertForCTC.freeze_feature_encoder

| Version | 4.9.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 0 |
| O | 1 | 1 | 0 |

transformers.TFWav2Vec2ForCTC.freeze_feature_extractor → transformers.TFWav2Vec2ForCTC.freeze_feature_encoder

| Version | 4.7.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 2 | 0 |
| O | 1 | 1 | 0 |

transformers.UniSpeechForCTC.freeze_feature_extractor → transformers.UniSpeechForCTC.freeze_feature_encoder

| Version | 4.12.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 1 | 1 | 0 |

transformers.UniSpeechSatForCTC.freeze_feature_extractor → transformers.UniSpeechSatForCTC.freeze_feature_encoder

| Version | 4.12.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 1 | 1 | 0 |

transformers.ViTFeatureExtractor → transformers.ViTImageProcessor

| Version | 4.5.0 | 4.6.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 4.47.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 0 | 6 | 6 | 6 | 6 | 6 | 6 |
| O | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 0 | 0 |

transformers.VideoMAEFeatureExtractor → transformers.VideoMAEImageProcessor

| Version | 4.22.0 | 4.24.0 | 4.25.1 | 4.32.0 | 4.44.0 | 5.0.0 | 5.4.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 0 | 4 | 4 | 4 | 4 | 4 |
| O | 6 | 6 | 6 | 6 | 6 | 0 | 0 |

transformers.Wav2Vec2ForCTC.freeze_feature_extractor → transformers.Wav2Vec2ForCTC.freeze_feature_encoder

| Version | 4.4.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 8 | 8 | 0 |

transformers.WavLMForCTC.freeze_feature_extractor → transformers.WavLMForCTC.freeze_feature_encoder

| Version | 4.15.0 | 4.16.0 | 5.0.0 |
| :-----: | :---: | :---: | :---: |
| U | 0 | 1 | 1 |
| O | 1 | 1 | 0 |

transformers.YolosFeatureExtractor → transformers.YolosImageProcessor

| Version | 4.19.0 | 4.25.1 | 4.32.0 | 4.37.0 | 4.38.0 | 4.42.0 | 5.0.0 | 5.4.0 | 5.18.0 |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| U | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| O | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 |
