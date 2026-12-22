# Deadlocks
import threading

class BankAccount:
    def __init__(self, balance, owner, account_id):
        self.balance = balance
        self.owner = owner
        self.id = account_id
        self.lock = threading.Lock()

def transfer_funds(from_account, to_account, amount):    
    # Code that creates a deadlock scenario by acquiring locks in different orders for two threads trying to transfer funds between two accounts.
    
    # print(f"Acquiring lock for {from_account.owner}'s account...")
    # with from_account.lock:
    #     print(f"Acquired lock for {from_account.owner}'s account. Now acquiring lock for {to_account.owner}'s account...")
    #     threading.Barrier(2).wait()  # Simulate a delay to increase the chance of deadlock
    #     with to_account.lock:
    #         print(f"Acquired lock for {to_account.owner}'s account. Transferring funds...")
    #         from_account.balance -= amount
    #         to_account.balance += amount
    #         print(f"Transferred ${amount} from {from_account.owner} to {to_account.owner}.")
    

    # based on the account IDs, we can acquire locks in a consistent order to avoid deadlocks. This way, both threads will always try to acquire the locks in the same order, preventing circular wait conditions.
    first_lock_to_acquire, second_lock_to_acquire = sorted([from_account, to_account], key=lambda acc: acc.id)

    print(f"Acquiring lock for {first_lock_to_acquire.owner}'s account...")
    with first_lock_to_acquire.lock:
        print(f"Acquired lock for {first_lock_to_acquire.owner}'s account. Now acquiring lock for {second_lock_to_acquire.owner}'s account...")
        with second_lock_to_acquire.lock:
            print(f"Acquired lock for {second_lock_to_acquire.owner}'s account. Transferring funds...")
            if from_account.balance < amount:
                raise ValueError(f"Insufficient funds in {from_account.owner}'s account.")
            from_account.balance -= amount
            to_account.balance += amount
            print(f"Transferred ${amount} from {from_account.owner} to {to_account.owner}.")
    return


def transfer_worker(from_account, to_account, amount):
    try:
        transfer_funds(from_account, to_account, amount)
    except ValueError as error:
        print(f"Transfer failed: {error}")

acc1 = BankAccount(1000, "Alice", 1)
acc2 = BankAccount(500, "Bob", 2)



user_threads = [
    threading.Thread(target=transfer_worker, args=(acc1, acc2, 100)),
    threading.Thread(target=transfer_worker, args=(acc2, acc1, 800)),
]

for t in user_threads:
    t.start()

for t in user_threads:
    t.join()    # it doesn't catch the execption raised in the thread ... it just waits for the thread to finish. So we create a function that will handle the error and which would in turn call the actual working function.

print(f"Alice's final balance: ${acc1.balance}")
print(f"Bob's final balance: ${acc2.balance}")
