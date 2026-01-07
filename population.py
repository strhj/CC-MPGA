import numpy as np


class Individual(object):
    def __init__(self, matrix, M, length):
        self.matrix = matrix
        self.fitness = np.zeros(M)
        self.metric = np.zeros(M)
        self.paretoRank = 1
        self.path = ''
        self.seq_num = len(self.matrix)
        self.seq_max_length = length
        self.type = 0
        # 0->(0.25, 0.25, 0.25, 0.25);1->(1/3, 1/3, 1/3, 0);2->(1/3, 1/3, 0, 1/3);
        # (move a gap, move a block, merge two blocks, divide two blocks);
