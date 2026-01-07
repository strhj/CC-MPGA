from algorithm import Algorithm


dataset_ids = [11, 12, 20, 30, 40, 50]
seq_nums = [38, 44, 41, 30, 49, 16]


if __name__ == '__main__':
    for i in range(len(dataset_ids)):
        f = open('results/RV' + str(dataset_ids[i]) + '/result.txt', 'w')
        Qsum = 0
        TCsum = 0
        for j in range(1, seq_nums[i] + 1):
            print('RV' + str(dataset_ids[i]) + ' ' + 'BB' + str(dataset_ids[i]) + str('%03d' % j))
            a = Algorithm(dataset_ids[i], j)
            value = a.run()
            Qsum = Qsum + value[0]
            TCsum = TCsum + value[1]
            f.write('BB' + str(dataset_ids[i]) + str('%03d' % j) + ': ' + str(value[0]) + ' ' + str(value[1]) + '\n')
            print()
        f.write('Qavg: ' + str(Qsum/seq_nums[i]) + ' TCavg: ' + str(TCsum/seq_nums[i]) + '\n')
        f.close()
