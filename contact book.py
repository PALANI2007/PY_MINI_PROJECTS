import csv

contact={}
try:
    with open("contact.csv","r") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 2:
                contact[row[0]]=row[1]
except FileNotFoundError:
    pass

while True:
    print("----------Welcome to Contact book📖----------")
    print("1.add contact")
    print("2.view contact")
    print("3.search contact")
    print("4.exit")
    chioce=int(input())

    if chioce==1:
        name=input("Enter name: ")
        p_number=input("Enter phone number: ")
        contact[name]=p_number
        with open("contact.csv","a",newline="") as f:
            writer=csv.writer(f)
            for n,p in contact.items():
                writer.writerow([n,p])
        print("contact added!!")
    
    elif chioce==2:
        print("_____All contacts_____")
        for name,p_number in contact.items():
            print(name, ":" ,p_number)
        if len(contact) == 0:
            print("contact is empty.")
    
    elif chioce==3:
        name=input("Enter find name: ")
        if name in contact:
            print(f"name : {name} , phone number : {contact[name]}")
        else:
            print("name not found!!")

    elif chioce==4:
        print("----------exit----------")
        break

    else:
        print("invalid input.")