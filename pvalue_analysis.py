import numpy as np
import scipy.stats as stats
import random
from statsmodels.stats.multitest import multipletests

def cohen_d(x, y):
    """
    Calculate Cohen's d effect size
    """
    diff = np.mean(x) - np.mean(y)
    n1, n2 = len(x), len(y)
    s1, s2 = np.var(x, ddof=1), np.var(y, ddof=1)
    pooled_std = np.sqrt(((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2))
    if pooled_std == 0:
        return 0
    return diff / pooled_std


def benjamini_hochberg_correction(p_values):
    """
    Use Benjamini-Hochberg method to correct the p-value
    Parameters:
    p_values (list or np.ndarray) p-value before correct
    Return:
    np.ndarray: p-value after correct
    """
    # method='fdr_bh' use Benjamini-Hochberg FDR method
    rejected, corrected_p_values, _, _ = multipletests(
        p_values,
        alpha=0.05,
        method='fdr_bh'
    )
    print(corrected_p_values)
    return corrected_p_values

if __name__ == '__main__':
    dataset_ids = [11, 12, 20, 30, 40, 50]
    algorithm = ['ClustalW', 'DIALIGN-TX', 'FSA-maxsn', 'ClustalO', 'Kalign3',
                 'T-Coffee', 'ProbCons', "Probalign", 'MSAProbS', "MAFFT-E",
                 'MAFFT-G', 'MAFFT-L', 'MUMMALS', 'MUSCLE', 'H4MSA', 'BSAGA',
                 'HGA', 'CC-MPGA', 'MPGA-control', 'MPGA-chance', 'MPGA']
    id = ['small', 'medium', 'large', 'xlarge']
    algorithm2 = ['CC-MPGA', 'MUSCLE5', 'FAMSA', 'ClustalO', 'Kalign3', 'BSAGA', 'UPP', 'MAFFT']

    res = open('./results/pvalue/pvalue_result.txt', 'w')
    for k in range(2):
        for j in range(len(algorithm)):
            if j == 17:
                continue
            p_values = []
            effect_sizes = []
            for i in range(len(dataset_ids)):
                if k == 0:
                    f = open('./results/pvalue/rawdata/' + str(algorithm[j]) + '_' + str(dataset_ids[i]) + '_Q.txt', 'r')
                    ref = open('./results/pvalue/rawdata/' + str(algorithm[17]) + '_' + str(dataset_ids[i]) + '_Q.txt', 'r')
                else:
                    f = open('./results/pvalue/rawdata/' + str(algorithm[j]) + '_' + str(dataset_ids[i]) + '_TC.txt', 'r')
                    ref = open('./results/pvalue/rawdata/' + str(algorithm[17]) + '_' + str(dataset_ids[i]) + '_TC.txt', 'r')
                line1 = f.readline()
                line1 = line1.strip()
                input1 = [float(num) for num in (str(line1)).split()]
                line2 = ref.readline()
                line2 = line2.strip()
                input2 = [float(num) for num in (str(line2)).split()]
                effect_sizes.append(cohen_d(input2, input1))
                f.close()
                ref.close()
                w_stat, p_value = stats.wilcoxon(input1, input2, alternative='less')
                p_values.append(p_value)

            p_values = benjamini_hochberg_correction(p_values)
            for i in range(len(dataset_ids)):
                if k == 0:
                    print("RV" + str(dataset_ids[i]) + ' ' + str(algorithm[j] + ' Q: '), '{:.2e}'.format(p_values[i]), '{:.2f}'.format(effect_sizes[i]), file=res)
                else:
                    print("RV" + str(dataset_ids[i]) + ' ' + str(algorithm[j] + ' TC: '), '{:.2e}'.format(p_values[i]), '{:.2f}'.format(effect_sizes[i]), file=res)

    # read the data of CC-MPGA and compared method to calculate p-value
    for k in range(2):
        for j in range(len(algorithm2)):
            if j == 0:
                continue
            p_values = []
            effect_sizes = []
            for i in range(len(id)):
                if k == 0:
                    f = open('./results/pvalue/rawdata/' + str(algorithm2[j]) + '_' + str(id[i]) + '_Q.txt', 'r')
                    ref = open('./results/pvalue/rawdata/' + str(algorithm2[0]) + '_' + str(id[i]) + '_Q.txt', 'r')
                else:
                    f = open('./results/pvalue/rawdata/' + str(algorithm2[j]) + '_' + str(id[i]) + '_TC.txt', 'r')
                    ref = open('./results/pvalue/rawdata/' + str(algorithm2[0]) + '_' + str(id[i]) + '_TC.txt', 'r')
                line1 = f.readline()
                line1 = line1.strip()
                input1 = [float(num) for num in (str(line1)).split()]
                line2 = ref.readline()
                line2 = line2.strip()
                input2 = [float(num) for num in (str(line2)).split()]
                effect_sizes.append(cohen_d(input2, input1))
                f.close()
                ref.close()
                w_stat, p_value = stats.wilcoxon(input1, input2, alternative='less')
                p_values.append(p_value)

            p_values = benjamini_hochberg_correction(p_values)
            for i in range(len(id)):
                if k == 0:
                    print(str(id[i]) + ' ' + str(algorithm2[j] + ' Q: '), '{:.2e}'.format(p_values[i]), '{:.2f}'.format(effect_sizes[i]), file=res)
                else:
                    print(str(id[i]) + ' ' + str(algorithm2[j] + ' TC: '), '{:.2e}'.format(p_values[i]), '{:.2f}'.format(effect_sizes[i]), file=res)