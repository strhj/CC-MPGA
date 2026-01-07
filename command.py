import subprocess


def execute_command(command):
    process = subprocess.Popen(command, shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE)
    process.stdin.write('exit\n'.encode())
    while subprocess.Popen.poll(process) is None:
        continue
    out = process.stdout.readlines()
    return out