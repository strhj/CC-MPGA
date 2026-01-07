num = [38, 44, 41, 30, 49, 16]
id = [11, 12, 20, 30, 40, 50]
paths = []
for i in range(len(id)):
    for j in range(num[i]):
        paths.append('./origindata/bb3_release/RV' + str(id[i]) + '/BB' + str(id[i]) + str('%03d' % (j+1)))


def prepare_ref():
    for path in paths:
        f = open(path + '.rsf', 'r')
        align_f = open(path + '_aligned.fasta', 'w')
        lines = f.readlines()
        s = 0
        cache_line = ''
        for line in lines:
            line = line.strip()
            if line != '' and line[0:4] == 'name':
                name = '>' + line[5:]
                align_f.write(name + '\n')
            if line != '' and line == 'sequence':
                s = 1
                continue
            if line[0] == '}':
                s = 0
            if s == 1:
                align_f.write(line+'\n')
        align_f.close()


def prepare_input():
    for path in paths:
        f = open(path + '.tfa', 'r')
        input_f = open(path + '.fasta', 'w')
        lines = f.readlines()
        cache_line = ''
        for line in lines:
            line = line.strip()
            # print(line)
            if line != '' and line[0] == '>':
                if cache_line != '':
                    while len(cache_line) > 60:
                        input_f.write(cache_line[:60] + '\n')
                        cache_line = cache_line[60:]
                    if cache_line != '':
                        input_f.write(cache_line + '\n')
                    cache_line = ''
                input_f.write(line+'\n')
            else:
                cache_line = str(cache_line) + str(line)
        while len(cache_line) > 60:
            input_f.write(cache_line[:60] + '\n')
            cache_line = cache_line[60:]
        if cache_line != '':
            input_f.write(cache_line + '\n')
        input_f.close()


if __name__ == '__main__':
    # prepare_input()
    prepare_ref()