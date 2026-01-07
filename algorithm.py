from command import execute_command
from population import Individual
import numpy as np
import random
import time
from copy import deepcopy
import shutil
import os

Blosum62 = [[4, -1, -2, -2, 0, -1, -1, 0, -2, -1, -1, -1, -1, -2, -1, 1, 0, -3, -2, 0, -2, -1, -1, -1, -4],  # A
            [-1, 5, 0, -2, -3, 1, 0, -2, 0, -3, -2, 2, -1, -3, -2, -1, -1, -3, -2, -3, -1, -2, 0, -1, -4],  # R
            [-2, 0, 6, 1, -3, 0, 0, 0, 1, -3, -3, 0, -2, -3, -2, 1, 0, -4, -2, -3, 4, -3, 0, -1, -4],  # N
            [-2, -2, 1, 6, -3, 0, 2, -1, -1, -3, -4, -1, -3, -3, -1, 0, -1, -4, -3, -3, 4, -3, 1, -1, -4],  # D
            [0, -3, -3, -3, 9, -3, -4, -3, -3, -1, -1, -3, -1, -2, -3, -1, -1, -2, -2, -1, -3, -1, -3, -1, -4],  # C
            [-1, 1, 0, 0, -3, 5, 2, -2, 0, -3, -2, 1, 0, -3, -1, 0, -1, -2, -1, -2, 0, -2, 4, -1, -4],  # Q
            [-1, 0, 0, 2, -4, 2, 5, -2, 0, -3, -3, 1, -2, -3, -1, 0, -1, -3, -2, -2, 1, -3, 4, -1, -4],  # E
            [0, -2, 0, -1, -3, -2, -2, 6, -2, -4, -4, -2, -3, -3, -2, 0, -2, -2, -3, -3, -1, -4, -2, -1, -4],  # G
            [-2, 0, 1, -1, -3, 0, 0, -2, 8, -3, -3, -1, -2, -1, -2, -1, -2, -2, 2, -3, 0, -3, 0, -1, -4],  # H
            [-1, -3, -3, -3, -1, -3, -3, -4, -3, 4, 2, -3, 1, 0, -3, -2, -1, -3, -1, 3, -3, 3, -3, -1, -4],  # I
            [-1, -2, -3, -4, -1, -2, -3, -4, -3, 2, 4, -2, 2, 0, -3, -2, -1, -2, -1, 1, -4, 3, -3, -1, -4],  # L
            [-1, 2, 0, -1, -3, 1, 1, -2, -1, -3, -2, 5, -1, -3, -1, 0, -1, -3, -2, -2, 0, -3, 1, -1, -4],  # K
            [-1, -1, -2, -3, -1, 0, -2, -3, -2, 1, 2, -1, 5, 0, -2, -1, -1, -1, -1, 1, -3, 2, -1, -1, -4],  # M
            [-2, -3, -3, -3, -2, -3, -3, -3, -1, 0, 0, -3, 0, 6, -4, -2, -2, 1, 3, -1, -3, 0, -3, -1, -4],  # F
            [-1, -2, -2, -1, -3, -1, -1, -2, -2, -3, -3, -1, -2, -4, 7, -1, -1, -4, -3, -2, -2, -3, -1, -1, -4],  # P
            [1, -1, 1, 0, -1, 0, 0, 0, -1, -2, -2, 0, -1, -2, -1, 4, 1, -3, -2, -2, 0, -2, 0, -1, -4],  # S
            [0, -1, 0, -1, -1, -1, -1, -2, -2, -1, -1, -1, -1, -2, -1, 1, 5, -2, -2, 0, -1, -1, -1, -1, -4],  # T
            [-3, -3, -4, -4, -2, -2, -3, -2, -2, -3, -2, -3, -1, 1, -4, -3, -2, 11, 2, -3, -4, -2, -2, -1, -4],  # W
            [-2, -2, -2, -3, -2, -1, -2, -3, 2, -1, -1, -2, -1, 3, -3, -2, -2, 2, 7, -1, -3, -1, -2, -1, -4],  # Y
            [0, -3, -3, -3, -1, -2, -2, -3, -3, 3, 1, -2, 1, -1, -2, -2, 0, -3, -1, 4, -3, 2, -2, -1, -4],  # V
            [-2, -1, 4, 4, -3, 0, 1, -1, 0, -3, -4, 0, -3, -3, -2, 0, -1, -4, -3, -3, 4, -3, 2, -2, -1, -4],  # B
            [-1, -2, -3, -3, -1, -2, -3, -4, -3, 3, 3, -3, 2, 0, -3, -2, -1, -2, -1, 2, -3, 3, -3, -1, -4],  # J
            [-1, 0, 0, 1, -3, 4, 4, -2, 0, -3, -3, 1, -1, -3, -1, 0, -1, -2, -2, -2, 0, -3, 4, -1, -4],  # Z
            [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -4],  # X
            [-4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, 1]]  # -
to = {}


class Algorithm(object):
    def __init__(self, dataset_id, seq_id):
        aligned_path = 'dataset/aligned_sequences/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str(
            '%03d' % seq_id) + '_aligned.txt'

        seq_name = []
        sequence = []
        probability = [[0.25, 0.5, 0.75, 1],
                       [1 / 3, 2 / 3, 1, 1],
                       [1 / 3, 2 / 3, 2 / 3, 1]]

        N = 50  # population size
        M = 2  # two objectives
        Archive_size = 50  # archive size

        to['A'] = 0
        to['R'] = 1
        to['N'] = 2
        to['D'] = 3
        to['C'] = 4
        to['Q'] = 5
        to['E'] = 6
        to['G'] = 7
        to['H'] = 8
        to['I'] = 9
        to['L'] = 10
        to['K'] = 11
        to['M'] = 12
        to['F'] = 13
        to['P'] = 14
        to['S'] = 15
        to['T'] = 16
        to['W'] = 17
        to['Y'] = 18
        to['V'] = 19
        to['B'] = 20
        to['J'] = 21
        to['Z'] = 22
        to['X'] = 23
        to['-'] = 24

        def initialize():
            populations = [[] for _ in range(M)]

            input_path = 'dataset/input/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str('%03d' % seq_id) + '.txt'
            f = open(input_path, 'r')
            lines = f.readlines()
            for line in lines:
                line = line.strip()
                if line[0] == '>':
                    seq_name.append(line)
                else:
                    sequence.append(line)
            f.close()

            initialize_path = 'initialize/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str(
                '%03d' % seq_id) + '.fasta'
            f = open(initialize_path, 'r')
            lines = f.readlines()
            km = []
            for line in lines:
                line = line.strip()
                if line[0] == '>':
                    km.append('')
                else:
                    km[len(km) - 1] = km[len(km) - 1] + line
            f.close()
            lc = 0
            for i in range(len(seq_name)):
                lc = max(lc, len(km[i]))

            f = open(aligned_path, 'r')
            lines = f.readlines()
            am = []
            for line in lines:
                line = line.strip()
                if line[0] == '>':
                    am.append('')
                else:
                    am[len(am) - 1] = am[len(am) - 1] + line
            f.close()
            matrix = []
            for j in range(len(seq_name)):
                l = []
                for p in range(len(am[j])):
                    if am[j][p] < 'A' or am[j][p] > 'Z':
                        l.append(p)
                matrix.append(l)
            individual = Individual(matrix, M, lc)
            ap = []
            ap.append(individual)
            cal_fitness(ap)
            print('the aligned fitness are: ', ap[0].fitness[0], ap[0].fitness[1])

            for k in range(M):
                for i in range(N):
                    matrix = []
                    for j in range(len(seq_name)):
                        if i == 0:
                            l = []
                            for p in range(len(km[j])):
                                if km[j][p] == '-':
                                    l.append(p)
                            matrix.append(l)
                        else:
                            l = random.sample(range(0, lc), lc - len(sequence[j]))
                            matrix.append(sorted(l))
                    individual = Individual(matrix, M, lc)
                    populations[k].append(individual)
            return populations

        def cal_s(path1, path2):
            f1 = open(path1, 'r')
            f2 = open(path2, 'r')
            lines1 = f1.readlines()
            am = []
            for line in lines1:
                line = line.strip()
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

            Q_score_up = 0
            Q_score_down = 0
            TC_score_up = 0
            TC_score_down = 0
            for j in range(len(am[0])):
                ref_match = 0
                test_match = 0
                for i in range(len(am)):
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

        def cal_score(archive):
            def save_to_file(archive):
                def generate_path(i):
                    path = 'results/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str(
                        '%03d' % seq_id) + '_result' + str(i) + '.fasta'
                    return path

                for i in range(len(archive)):
                    archive[i].path = generate_path(i)
                    f = open(archive[i].path, 'w')
                    for j in range(len(seq_name)):
                        f.write(seq_name[j] + '\n')
                        seq_now = 0
                        gap_now = 0
                        new_seq = ''
                        while gap_now != len(archive[i].matrix[j]) or seq_now != len(sequence[j]):
                            if gap_now != len(archive[i].matrix[j]) and archive[i].matrix[j][gap_now] == len(new_seq):
                                new_seq = new_seq + '-'
                                gap_now = gap_now + 1
                            else:
                                new_seq = new_seq + sequence[j][seq_now]
                                seq_now = seq_now + 1
                        while len(new_seq) > 60:
                            f.write(new_seq[:60] + '\n')
                            new_seq = new_seq[60:]
                        if new_seq != '':
                            f.write(new_seq + '\n')

            save_to_file(archive)
            for i in range(len(archive)):
                command = 'qscore -test %s -ref %s' % (archive[i].path, aligned_path)
                out = execute_command(command)
                out = str(out)
                for l in range(len(out)):
                    if out[l] == 'Q':
                        j = l + 2
                        while out[j] != ';':
                            j = j + 1
                        archive[i].metric[0] = float(out[l + 2:j])
                    if out[l] == 'T' and out[l + 1] == 'C':
                        j = l + 3
                        while out[j] != '\\':
                            j = j + 1
                        archive[i].metric[1] = float(out[l + 3:j])

            Qmax = -1e9
            TCmax = -1e9
            Qmax_path = ''
            TCmax_path = ''
            for i in range(len(archive)):
                if archive[i].metric[0] >= Qmax:
                    Qmax = archive[i].metric[0]
                    Qmax_path = archive[i].path
                if archive[i].metric[1] >= TCmax:
                    TCmax = archive[i].metric[1]
                    TCmax_path = archive[i].path
            print('The Q and TC results are: ' + str(Qmax) + ' ' + str(TCmax))

            Qresult_path = 'results/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str(
                '%03d' % seq_id) + '_resultQ.txt'
            TCresult_path = 'results/RV' + str(dataset_id) + '/BB' + str(dataset_id) + str(
                '%03d' % seq_id) + '_resultTC.txt'
            shutil.copyfile(Qmax_path, Qresult_path)
            shutil.copyfile(TCmax_path, TCresult_path)
            for i in range(len(archive)):
                os.remove(archive[i].path)
            return [Qmax, TCmax]

        def cal_fitness(pop):
            def SP_score(matrix):
                SP_score = 0
                for j in range(len(matrix[0])):
                    for i in range(1, len(matrix)):
                        for k in range(0, i):
                            # if matrix[i][j] == '-' or matrix[k][j] == '-':
                            #     SP_score = SP_score + 0
                            # else:
                            SP_score = SP_score + Blosum62[to[matrix[i][j]]][to[matrix[k][j]]]
                return SP_score

            def TC_score(matrix):
                TC_score = 0
                for j in range(len(matrix[0])):
                    pd = 1
                    for i in range(1, len(matrix)):
                        if matrix[0][j] != matrix[i][j]:
                            pd = 0
                            break
                    TC_score = TC_score + pd
                return TC_score

            for i in range(len(pop)):
                matrix = []
                for j in range(len(seq_name)):
                    seq_now = 0
                    gap_now = 0
                    new_seq = ''
                    while gap_now != len(pop[i].matrix[j]) or seq_now != len(sequence[j]):
                        if gap_now != len(pop[i].matrix[j]) and pop[i].matrix[j][gap_now] == len(new_seq):
                            new_seq = new_seq + '-'
                            gap_now = gap_now + 1
                        else:
                            # if seq_now == len(sequence[j]):
                            #     print(len(pop[i].matrix[j]), len(sequence[j]), pop[i].seq_max_length, pop[i].type)
                            #     print(pop[i].matrix[j])
                            new_seq = new_seq + sequence[j][seq_now]
                            seq_now = seq_now + 1
                    matrix.append(new_seq)
                pop[i].fitness[0] = SP_score(matrix)
                pop[i].fitness[1] = TC_score(matrix)

        def archive_update(archive, populations):
            archive_copy = []
            pop_copy = []
            for i in range(len(archive)):
                archive_copy.append(deepcopy(archive[i]))
            archive2 = []
            for i in range(len(archive)):
                pass
            for k in range(M):
                for i in range(len(populations[k])):
                    pop_copy.append(deepcopy(populations[k][i]))
            s = archive_copy + pop_copy
            front_dict = nonDominatedSort(s)
            temp_archive = [s[i] for i in front_dict[1]]
            temp_fitness = np.array([x.fitness for x in temp_archive])
            if len(temp_archive) > Archive_size:
                temp_archive = delete_archive(temp_archive, temp_fitness)
            return temp_archive

        def nonDominatedSort(pop):
            objs = []
            for x in pop:
                objs.append(x.fitness)
            objs = np.array(objs)
            index_energys = np.arange(len(objs))
            rank = 1
            front_dict = {}
            while objs.shape[0] != 0:
                current_front = np.ones(objs.shape[0], dtype=bool)
                for i, obj in enumerate(objs):
                    current_front[i] = np.all(np.any(objs <= obj, axis=1))
                for x in index_energys[current_front]:
                    pop[x].paretoRank = rank
                front_dict[rank] = index_energys[current_front]
                objs = objs[~current_front]
                index_energys = index_energys[~current_front]
                rank = rank + 1
            return front_dict

        def delete_archive(temp_archive, temp_fitness):
            num_archive = len(temp_archive)
            mesh_div = 20
            obj_max = np.max(temp_fitness, axis=0)
            obj_min = np.min(temp_fitness, axis=0)
            div = (obj_max - obj_min) / mesh_div
            div = np.tile(div, (num_archive, 1))
            obj_min = np.tile(obj_min, (num_archive, 1))
            grid_location = np.floor((temp_fitness - obj_min) / div)
            grid_location[grid_location >= mesh_div] = mesh_div - 1
            grid_location[np.isnan(grid_location)] = 0
            _, _, site = np.unique(grid_location, return_index=True, return_inverse=True, axis=0)
            crowd_degree = np.histogram(site, np.max(site) + 1)[0]
            del_index = np.zeros(num_archive, dtype=bool)
            while np.sum(del_index) < num_archive - Archive_size:
                max_grid = np.where(crowd_degree == max(crowd_degree))[0]
                temp = np.random.randint(0, len(max_grid))
                grid = max_grid[temp]
                in_grid = np.where(site == grid)[0]
                temp = np.random.randint(0, len(in_grid))
                p = in_grid[temp]
                del_index[p] = True
                site[p] = -100
                crowd_degree[grid] = crowd_degree[grid] - 1
            del_index = np.where(del_index == 1)[0]
            return [temp_archive[x] for x in range(len(temp_archive)) if x not in del_index]

        def mutation(individual):
            m_individual = deepcopy(individual)
            r = random.random()
            operator_id = 0
            while r > probability[m_individual.type][operator_id]:
                operator_id = operator_id + 1

            j = random.randint(0, len(m_individual.matrix) - 1)
            # move a gap
            if operator_id == 0:
                l = random.randint(0, len(m_individual.matrix[j]) - 1)
                new_position = random.randint(0, m_individual.seq_max_length - 1)
                if new_position <= m_individual.matrix[j][l]:
                    for k in range(0, l):
                        if m_individual.matrix[j][k] >= new_position:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] + 1
                elif new_position > m_individual.matrix[j][l]:
                    for k in range(l + 1, len(m_individual.matrix[j])):
                        if m_individual.matrix[j][k] <= new_position:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] - 1
                m_individual.matrix[j][l] = new_position
                m_individual.matrix[j] = sorted(m_individual.matrix[j])
                m_individual.type = 0
            # move a block
            elif operator_id == 1:
                l = random.randint(0, len(m_individual.matrix[j]) - 1)
                r = l
                while r + 1 < len(m_individual.matrix[j]) and m_individual.matrix[j][r + 1] - m_individual.matrix[j][
                    l] == (r + 1) - l:
                    r = r + 1
                while l - 1 >= 0 and m_individual.matrix[j][r] - m_individual.matrix[j][l - 1] == r - (l - 1):
                    l = l - 1
                d = random.randint(0 - m_individual.matrix[j][l],
                                   m_individual.seq_max_length - 1 - m_individual.matrix[j][r])
                if d < 0:
                    for k in range(0, l):
                        if m_individual.matrix[j][k] >= m_individual.matrix[j][l] + d:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] + (r - l + 1)
                elif d > 0:
                    for k in range(r + 1, len(m_individual.matrix[j])):
                        if m_individual.matrix[j][k] <= m_individual.matrix[j][r] + d:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] - (r - l + 1)
                for k in range(l, r + 1):
                    m_individual.matrix[j][k] = m_individual.matrix[j][k] + d
                m_individual.matrix[j] = sorted(m_individual.matrix[j])
                m_individual.type = 0
            # merge two blocks
            elif operator_id == 2:
                l1 = random.randint(0, len(m_individual.matrix[j]) - 1)
                l2 = random.randint(0, len(m_individual.matrix[j]) - 1)
                r1 = l1
                r2 = l2
                while r1 + 1 < len(m_individual.matrix[j]) and m_individual.matrix[j][r1 + 1] - m_individual.matrix[j][
                    l1] == (r1 + 1) - l1:
                    r1 = r1 + 1
                while l1 - 1 >= 0 and m_individual.matrix[j][r1] - m_individual.matrix[j][l1 - 1] == r1 - (l1 - 1):
                    l1 = l1 - 1
                while r2 + 1 < len(m_individual.matrix[j]) and m_individual.matrix[j][r2 + 1] - m_individual.matrix[j][
                    l2] == (r2 + 1) - l2:
                    r2 = r2 + 1
                while l2 - 1 >= 0 and m_individual.matrix[j][r2] - m_individual.matrix[j][l2 - 1] == r2 - (l2 - 1):
                    l2 = l2 - 1
                d = 0
                if l2 > r1:
                    d = d + m_individual.matrix[j][l2] - m_individual.matrix[j][r1] - 1
                    for k in range(r1 + 1, len(m_individual.matrix[j])):
                        if m_individual.matrix[j][k] <= m_individual.matrix[j][r1] + d:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] - (r1 - l1 + 1)
                elif l1 > r2:
                    d = d - (m_individual.matrix[j][l1] - m_individual.matrix[j][r2] - 1)
                    for k in range(0, l1):
                        if m_individual.matrix[j][k] >= m_individual.matrix[j][l1] + d:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] + (r1 - l1 + 1)
                for k in range(l1, r1 + 1):
                    m_individual.matrix[j][k] = m_individual.matrix[j][k] + d
                m_individual.matrix[j] = sorted(m_individual.matrix[j])
                m_individual.type = 1
            # divide two blocks
            elif operator_id == 3:
                l = random.randint(0, len(m_individual.matrix[j]) - 1)
                r = l
                while r + 1 < len(m_individual.matrix[j]) and m_individual.matrix[j][r + 1] - m_individual.matrix[j][
                    l] == (r + 1) - l:
                    r = r + 1
                while l - 1 >= 0 and m_individual.matrix[j][r] - m_individual.matrix[j][l - 1] == r - (l - 1):
                    l = l - 1
                if r != l:
                    for k in range(r + 1, len(m_individual.matrix[j])):
                        m_individual.matrix[j][k] = m_individual.matrix[j][k] - (r - l + 1)
                    mid = l + int((r - l + 1) / 2) - 1
                    position1 = random.randint(0, m_individual.seq_max_length - (r - l + 1))
                    for k in range(0, len(m_individual.matrix[j])):
                        if l <= k <= r:
                            continue
                        if m_individual.matrix[j][k] >= position1:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] + (mid - l + 1)
                    for k in range(l, mid + 1):
                        m_individual.matrix[j][k] = position1 + (k - l)
                    position2 = random.randint(0, m_individual.seq_max_length - (r - mid))
                    for k in range(0, len(m_individual.matrix[j])):
                        if mid + 1 <= k <= r:
                            continue
                        if m_individual.matrix[j][k] >= position2:
                            m_individual.matrix[j][k] = m_individual.matrix[j][k] + (r - mid)
                    for k in range(mid + 1, r + 1):
                        m_individual.matrix[j][k] = position2 + (k - mid - 1)
                    m_individual.matrix[j] = sorted(m_individual.matrix[j])
                    m_individual.type = 2
            return m_individual

        def crossover(individual1, individual2):
            r_list = []
            c_individual = deepcopy(individual1)
            for i in range(individual1.seq_num):
                r_list.append(random.randint(0, individual1.seq_max_length - 1))
            for i in range(individual1.seq_num):
                r1 = random.random()
                line = []
                for j in range(len(individual1.matrix[i])):
                    if r1 < 0.5:
                        if individual1.matrix[i][j] <= r_list[i]:
                            line.append(individual1.matrix[i][j])
                        elif individual2.matrix[i][j] > r_list[i]:
                            line.append(individual2.matrix[i][j])
                    elif r1 >= 0.5:
                        if individual1.matrix[i][j] > r_list[i]:
                            line.append(individual1.matrix[i][j])
                        elif individual2.matrix[i][j] <= r_list[i]:
                            line.append(individual2.matrix[i][j])
                if len(line) == len(individual1.matrix[i]):
                    c_individual.matrix[i] = sorted(line)
            return c_individual

        # def check(new_individual):
        #     for i in range(len(new_individual.matrix)):
        #         for j in range(1, len(new_individual.matrix[i])):
        #             if new_individual.matrix[i][j] <= new_individual.matrix[i][j-1]:
        #                 print(new_individual.matrix[i])
        #                 return 1
        #         if len(new_individual.matrix[i]) + len(sequence[i]) != new_individual.seq_max_length:
        #             return 1
        #     return 0

        def offspring_update(populations, archive):
            pop1 = [[] for _ in range(M)]
            for k in range(M):
                for i in range(len(populations[k])):
                    individual1 = deepcopy(populations[k][i])
                    r1 = random.randint(0, len(archive) - 1)
                    individual2 = deepcopy(archive[r1])
                    new_individual = crossover(individual1, individual2)
                    new_individual = mutation(new_individual)
                    # if check(new_individual):
                    #     print('error type:' + str(new_individual.type))
                    pop1[k].append(new_individual)
            return pop1

        def run():
            time1 = time.time()
            archive = []
            f1max = -1e9
            f2max = -1e9
            populations = initialize()
            for k in range(M):
                cal_fitness(populations[k])
            archive = archive_update(archive, populations)

            for i in range(len(archive)):
                if archive[i].fitness[0] >= f1max:
                    f1max = archive[i].fitness[0]
                if archive[i].fitness[1] >= f2max:
                    f2max = archive[i].fitness[1]
            print(str(0) + ': ' + str(f1max) + ' ' + str(f2max) + ' ' + str(len(archive)))

            g = 1
            while g <= 100:
                offspring = offspring_update(populations, archive)
                for k in range(M):
                    cal_fitness(offspring[k])
                archive = archive_update(archive, offspring)
                for k in range(M):
                    for i in range(len(populations[k])):
                        if offspring[k][i].fitness[k] >= populations[k][i].fitness[k]:
                            populations[k][i] = deepcopy(offspring[k][i])

                for i in range(len(archive)):
                    if archive[i].fitness[0] >= f1max:
                        f1max = archive[i].fitness[0]
                    if archive[i].fitness[1] >= f2max:
                        f2max = archive[i].fitness[1]
                if g == 100:
                    print(str(g) + ': ' + str(f1max) + ' ' + str(f2max) + ' ' + str(len(archive)))
                g = g + 1

            # print('Total time:', time.time() - time1)
            return cal_score(archive)

        self.result = run()

    def run(self):
        return self.result
