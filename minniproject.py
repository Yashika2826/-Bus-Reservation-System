import os
File_name='bus_seats.txt'
total_seats=10
#iniliaze seats
def initialize_seats():
    if not os.path.exists(File_name):
        with open(File_name,'w')as f:
            for i in range(1,total_seats+1):
                f.write(f'{i},Empty\n')
#view seats
def view_seats():
    print('\n seat status:')
    with open(File_name,'r')as f:
        for line in f:
            seat,status=line.strip().split(',')
            print(f'seat{seat}:{status}')
#ticket price
def calculate_price(seat_no):
    seat_no=int(seat_no) 
    if 1<= seat_no <=5:
        return 500  
    elif 6<= seat_no <=10 :
        return 700
    else:
        return 0      
#book seat
def book_seat():
    seat_no =input('Enter seat Number to book:')
    updated=[]
    found=False
    with open(File_name,'r') as f:
        for line in f:
            seat,status=line.strip().split(',')
            if seat == seat_no:
                found=True
                if status == 'Empty':
                    name= input('Enter passenger name:')
                    price=calculate_price(seat_no)
                    updated.append(f'{seat},{name}\n')
                    print('\n Booking sucessful!')
                    print('TICKET')
                    print('Passenger:',name)
                    print('Seat No:',seat)
                    print('price:',price)
                    print('--')
                else:
                    updated.append(line)
                    print('Seat already booked!')
            else:
                    updated.append(line)
                    if not found:
                        print("Invalid seat Number!")
                        return
                    with open(File_name,'w')as f:
                        f.writelines(updated)
                        
#cancel seat
def cancel_seat():
    seat_no = input("Enter seat number to cancel: ")
    updated = []
    found = False

    with open(File_name, "r") as f:
        for line in f:
            seat, status = line.strip().split(",")

            if seat == seat_no:
                found = True
                if status != "Empty":
                    updated.append(f"{seat},Empty\n")
                    print(" Booking Cancelled!")
                else:
                    updated.append(line)
                    print(" Seat already empty!")
            else:
                updated.append(line)

    if not found:
        print("Invalid seat number!")
        return

    with open(File_name, "w") as f:
        f.writelines(updated)
#main menu
def menu():
    initialize_seats()

    while True:
        print("\n====== Bus Reservation System ======")
        print("1. View Seats")
        print("2. Book Seat")
        print("3. Cancel Seat")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_seats()
        elif choice == "2":
            book_seat()
        elif choice == "3":
            cancel_seat()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Try again.")


menu()