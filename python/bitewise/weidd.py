def recursao(x):
    if x == 1:
        return ''
    if x&1:
        x = (x*3)+1
        return str(x) + ' ' + recursao(x)
    else:
        x >>=1
        return str(x) + ' ' + recursao(x)


def main():
    n = int(input())
    print(f'{n} {recursao(n)}')
main()