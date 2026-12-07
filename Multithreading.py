# Problem 1: Print a multiplication table
import threading
def table():
    for i in range(1, 11):
        print("7 x", i, "=", 7 * i)
t = threading.Thread(target=table)
t.start()
t.join()
print("Main program finished")

#Problem 2: Three independent counters
import threading
def counter(name):
    for i in range(1, 6):
        print(name, ":", i)

t1 = threading.Thread(target=counter, args=("Thread 1",))
t2 = threading.Thread(target=counter, args=("Thread 2",))
t3 = threading.Thread(target=counter, args=("Thread 3",))
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("All threads finished")

#Problem 3: Student result processor
import threading
def result(name, marks):
    if marks >= 40:
        print(name, "- Pass")
    else:
        print(name, "- Fail")
t = threading.Thread(target=result, args=("Akshu", 85))
t.start()
t.join()

#Problem 4: Thread using a class
import threading
class MyThread(threading.Thread):
    def run(self):
        for i in range(5):
            print("My name is Akshu")
t = MyThread()
t.start()
t.join()
print("Thread finished")

#Problem 5: Use two object methods
import threading
class MyWork:
    def download_report(self):
        print("Downloading report...")

    def send_email(self):
        print("Sending email...")
obj = MyWork()
t1 = threading.Thread(target=obj.download_report)
t2 = threading.Thread(target=obj.send_email)
t1.start()
t2.start()
t1.join()
t2.join()
print("All work completed")

#Problem 6: Thread names and status
import threading
import time
def work():
    print("Thread is working...")
    time.sleep(2)

t1 = threading.Thread(target=work, name="First Thread")
t2 = threading.Thread(target=work, name="Second Thread")
t1.start()
t2.start()
print(t1.name, t1.is_alive())
print(t2.name, t2.is_alive())
t1.join()
t2.join()
print(t1.name, t1.is_alive())
print(t2.name, t2.is_alive())

#Problem 7: Safe ticket booking
import threading
seats = 5
lock = threading.Lock()
def book_ticket():
    global seats

    with lock:
        if seats > 0:
            seats = seats - 1
            print("Ticket booked. Seats left:", seats)
        else:
            print("Sorry No seats available.")
threads = []
for i in range(7):
    t = threading.Thread(target=book_ticket)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
print("Final seats:", seats)

#Problem 8: Limited parking slots
import threading
import time
parking = threading.Semaphore(3)
def car(name):
    with parking:
        print(name, "entered parking")
        time.sleep(2)
        print(name, "left parking")

threads = []
for i in range(1, 6):
    t = threading.Thread(target=car, args=("Car " + str(i),))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
print("All cars finished")

#Problem 9: Event-based start
import threading
import time
event = threading.Event()

def worker():
    print("Worker is waiting...")
    event.wait()
    print("Worker started working!")

t = threading.Thread(target=worker)
t.start()
print("Main thread is preparing...")
time.sleep(2)
event.set()
t.join()
print("Program finished")

#Problem 10: Background task manager
import threading
import time
def backup():
    print("File backup started")
    time.sleep(2)
    print("File backup completed")

def report():
    print("Report generation started")
    time.sleep(3)
    print("Report generation completed")

def notification():
    print("Notification started")
    time.sleep(1)
    print("Notification sent")

t1 = threading.Thread(target=backup)
t2 = threading.Thread(target=report)
t3 = threading.Thread(target=notification)

t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("All tasks completed successfully")