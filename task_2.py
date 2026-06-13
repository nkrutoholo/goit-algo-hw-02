from collections import deque

def prepare_string(string: str) -> list:
    return list(string.lower().replace(' ', ''))

def is_polindrome(string: str) -> bool:
    text = prepare_string(string)
    d = deque(text)
    while len(d) >= 2:
        if d.pop() == d.popleft():
            continue
        else:
            return False
    return True

def main():
    tests = [
        'level',
        'abba',
        'python',
        'A roza upala na lapu Azora',
        'Was it a car or a cat I saw',
        'Hello world',
    ]
    for s in tests:
        print(f'{s} -> {is_polindrome(s)}')

if __name__ == '__main__':
    main()


