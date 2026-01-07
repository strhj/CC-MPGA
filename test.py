import os
import random
import time
from command import execute_command

dataset_ids = [11, 12, 20, 30, 40, 50]
seq_nums = [38, 44, 41, 30, 49, 16]
algorithm_example = ['MSAProbS', 'clustalo', 'kalign3', 'muscle', 'final']

def execute_MSAProbS():
    for i in range(len(dataset_ids)):
        for j in range(1, seq_nums[i] + 1):
            input_path = 'origindata/bb3_release/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.tfa'
            output_path = 'MSAProbS/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            command = 'MSAProbs %s -o %s' % (input_path, output_path)
            os.system(command)


def execute_clustalo():
    for i in range(len(dataset_ids)):
        for j in range(1, seq_nums[i] + 1):
            input_path = 'dataset/input/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            output_path = 'clustalo/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            command = 'clustalo --force -i %s -o %s' % (input_path, output_path)
            os.system(command)


def execute_kalign3():
    for i in range(len(dataset_ids)):
        for j in range(1, seq_nums[i] + 1):
            input_path = 'origindata/bb3_release/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.tfa'
            output_path = 'kalign3/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            command = 'kalign -i %s -o %s' % (input_path, output_path)
            os.system(command)


def execute_muscle():
    for i in range(len(dataset_ids)):
        for j in range(1, seq_nums[i] + 1):
            input_path = 'dataset/input/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            output_path = 'muscle/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            command = 'muscle -align %s -output %s' % (input_path, output_path)
            os.system(command)


def get_result(index):
    def cal_score(path1, path2):
        f1 = open(path1, 'r')
        f2 = open(path2, 'r')
        lines1 = f1.readlines()
        am = []
        for line in lines1:
            line = line.strip()
            if line == '':
                continue
            if line[0] == '>':
                am.append('')
            else:
                am[len(am) - 1] = am[len(am) - 1] + line
        lines2 = f2.readlines()
        bm = []
        for line in lines2:
            line = line.strip()
            if line[0] == '>':
                bm.append('')
            else:
                bm[len(bm) - 1] = bm[len(bm) - 1] + line
        # print(len(am), len(bm))

        Q_score_up = 0
        Q_score_down = 0
        TC_score_up = 0
        TC_score_down = 0
        length = min(len(am[0]), len(bm[0]))
        for j in range(length):
            ref_match = 0
            test_match = 0
            for i in range(len(am)):
                if j == 1:
                    print(am[i])
                    print(bm[i])
                if 'A' <= bm[i][j] <= 'Z':
                    ref_match = ref_match + 1
                    if am[i][j] == bm[i][j]:
                        test_match = test_match + 1
            if ref_match != 0:
                TC_score_down = TC_score_down + 1
            if ref_match == test_match:
                TC_score_up = TC_score_up + 1
            Q_score_up = Q_score_up + test_match * (test_match - 1) / 2
            Q_score_down = Q_score_down + ref_match * (ref_match - 1) / 2
        Q_score = Q_score_up / Q_score_down
        TC_score = TC_score_up / TC_score_down
        f1.close()
        f2.close()
        return Q_score, TC_score

    resultfile = open(algorithm_example[index] + '_result.txt', 'w')
    for i in range(len(seq_nums)):
        Qsum = 0
        TCsum = 0
        for j in range(1, seq_nums[i] + 1):
            result_path = str(algorithm_example[index]) + '/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta'
            ref_path = 'dataset/aligned_sequences/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '_aligned.fasta'

            # Q, TC = cal_score(result_path, ref_path)
            command = 'qscore -test %s -ref %s' % (result_path, ref_path)
            out = execute_command(command)
            out = str(out)
            Q = 0
            TC = 0
            for l in range(len(out)):
                if out[l] == 'Q':
                    k = l + 2
                    while out[k] != ';':
                        k = k + 1
                    Q = float(out[l + 2:k])
                if out[l] == 'T' and out[l + 1] == 'C':
                    k = l + 3
                    while out[k] != '\\':
                        k = k + 1
                    TC = float(out[l + 3:k])
            print(str(Q) + ' ' + str(TC))
            Qsum = Qsum + Q
            TCsum = TCsum + TC
            resultfile.write(
                'RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str('%03d' % j) + ': ' + str(Q) + ' ' + str(
                    TC) + '\n')
        print('RV' + str(dataset_ids[i]) + ': ' + str(Qsum / seq_nums[i]) + ' ' + str(TCsum / seq_nums[i]))
        resultfile.write('RV' + str(dataset_ids[i]) + ': ' + str(Qsum / seq_nums[i]) + ' ' + str(TCsum / seq_nums[i]) + '\n')


def unfold():
    for i in range(len(dataset_ids)):
        for j in range(1, seq_nums[i] + 1):
            result_path = open('initialize/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.txt', 'w')
            input_path = open('initialize/RV' + str(dataset_ids[i]) + '/BB' + str(dataset_ids[i]) + str(
                '%03d' % j) + '.fasta', 'r')
            lines = input_path.readlines()
            pd = 0
            for line in lines:
                line = line.strip()
                if line[0] == '>':
                    if pd == 0:
                        pd = 1
                    elif pd == 1:
                        result_path.write('\n')
                    result_path.write(line + '\n')
                else:
                    result_path.write(line)
            result_path.close()


def cal_kalign2():
    wf = open('ef.txt', 'w')
    input_path = './kalign2.txt'
    f = open(input_path, 'r')
    lines = f.readlines()
    tc = 0
    q = 0
    ct = 0
    for line in lines:
        print(line[93:], end='', file=wf)
        pd = 0
        score = ''
        for i in range(len(line)):
            if line[i] == '=' and line[i-1] == 'Q':
                pd = 1
                continue
            elif line[i] == '=' and line[i-1] == 'C':
                pd = 2
                continue
            if pd == 1 and line[i] == ';':
                print(float(score), end=' ')
                q = q + float(score)
                pd = 0
            if pd == 2 and i == len(line) - 1:
                print(float(score))
                tc = tc + float(score)
            if pd != 0:
                score = score + line[i]
            else:
                score = ''
        ct = ct + 1
        if ct == 218:
            print(line)
            break

    qavg = q / ct
    tcavg = tc / ct
    print(qavg,tcavg)
    wf.close()


if __name__ == '__main__':
    pass
    # time1 = time.time()
    # execute_clustalo()
    # execute_muscle()
    # execute_kalign3()
    # cal_kalign2()
    # get_result(1)
    # execute_clustalo()
    # command = 'qscore -test %s -ref %s' % ('./MUSCLE5/RV11/BB11003.fasta', './dataset/aligned_sequences/RV11/BB11003_aligned.fasta')
    # out = execute_command(command)
    # out = str(out)
    # print(out)
    # execute_muscle()
    # print('Total time:', time.time() - time1)