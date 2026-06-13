import uuid
from queue import Queue

q = Queue()

def generate_request():
    request = uuid.uuid4()
    q.put(request)
    print(f'Request generated: {request}')

def process_request():
    if not q.empty():
        request = q.get()
        print(f'Request processed: {request}')
    else:
        print('Queue is empty')

def generate_and_process_request():
    generate_request()
    process_request()

def main():
    generate_and_process_request()
    while True:
        inp = input('Write exit for exit or click enter for continue: ')
        if inp == 'exit':
            print('Goodbye!')
            break
        else:
            generate_and_process_request()


if __name__ == '__main__':
    main()
