# import time
# from multiprocessing import Process

# def ask_user():
#     start = time.time()
#     user_input = input('Enter your name: ')
#     greet = f"Hello, {user_input}"
#     print(greet)
#     print(f'ask_user, {time.time() - start}')

# def complex_calculation():
#     start = time.time()
#     print('Started Calculating...')
#     [x**2 for x in range(20000000)]
#     print(f'Complex Calculation, {time.time() - start}')

# if __name__ == "__main__":

#     start = time.time()
#     ask_user()
#     complex_calculation()
#     print(f'Single process total time: {time.time() - start}')

#     process = Process(target=complex_calculation)
#     process.start()

#     start = time.time()
#     ask_user()

#     process.join()
#     print(f'Two process total time: {time.time() - start}')

def countdown(n):
    while n > 0:
        yield n
        n -= 1


tasks = [countdown(10), countdown(5), countdown(20)]

while tasks:
    task = tasks[0]
    tasks.remove(task)
    try:
        x = next(task)
        print(x)
        tasks.append(task)
    except StopIteration:
        print('Task finished')