import mysql.connector as sql
mycon=sql.connect(host='localhost',user='your_username',passwd='your_password',database='your_database')
if mycon.is_connected()== False:
    print("error connecting to MySql database")
cursor = mycon.cursor()
def SelectAll():
    cursor.reset()
    cursor.execute("select * from employee")
    data = cursor.fetchall()
    count = cursor.rowcount
    print("Total number of Records retrieved from result set:",count)
    for row in data:
        print(row)
def Selectspecific():
    cursor.reset()
    while True:
        r=input("Enter the eno whose record you want to display:")
        cursor.execute("Select * from employee where empno=%r" %(r,))
        data=cursor.fetchone()
        print(data)
        ch=input("Do you want to display another record{y/n}:")
        if ch.upper()=='N':
                break
def Select_salarynew(n):
    cursor.reset()
    cursor.execute("select * from employee where salary>%s"%(n,))
    data = cursor.fetchall()
    count = cursor.rowcount
    print("Total number of Records retrieved from result set:",count)
    for row in data:
        print(row)
def Select_salaryrange(m,n):
    cursor.reset()
    cursor.execute("select * from employee where salary between %s and %s" %(m,n))
    data = cursor.fetchall()
    count = cursor.rowcount
    print("Total number of Records retrieved from result set:",count)
    for row in data:
        print(row)
def Selectemployee(m,n):
    cursor.reset()
    cursor.execute("Select * from employee where salary>%s and deptno ='%s'"%(m,n))
    data = cursor.fetchall()
    count = cursor.rowcount
    print("Total number of Records retrieved from result set:",count)
    for row in data:
        print(row)
def insertrecord():
    while True:
        e=input("Enter the eno:")
        n=input("Enter the ename:")
        j=input("Enter the job:")
        s=int(input("Enter the salary:"))
        k=input("Enter doj:")
        d=int(input("enter deptno.:"))
        query1=("insert into employee values('%s','%s','%s',%s,'%s',%s)"%(e,n,j,s,k,d,))
        cursor.execute(query1)
        mycon.commit()
        ch=input("Do u want to insert another record{y/n}:")
        if ch.upper()=='N':
            break
def modify():
    cursor.reset()
    while True:
            f=input("Enter the eno whose record you want to modify:")
            r=input("Enter input the new eno:")
            n=input("Enter the new ename:")
            m=input("Enter the new job:")
            s=int(input("Enter the new salary:"))
            k=input("Enter new doj:")
            j=int(input("enter new deptno:"))
            query1=("update employee set empno='%s',ename='%s',job='%s',salary=%s,doj='%s',deptno=%s where empno='%s'"%(r,n,m,s,k,j,f,))
            cursor.execute(query1)
            mycon.commit()
            ch=input("Do you want to modify another record{y/n}:")
            if ch.upper()=='N':
                break
def deleterecord():
    cursor.reset()
    while True:
        r=input("Enter the eno whose record you want to delete:")
        cursor.execute("delete from employee where empno=%r" %(r,))
        mycon.commit()
        ch=input("Do you want to delete another record{y/n}:")
        if ch.upper()=='N':
            break
def cleanup():
    mycon.close()
ch=0
while ch!=9:
    print("MENU")
    print("-----")
    print("1. Display all Records")
    print("2. Display record of a particular eno")
    print("3. Display records whose salary is greater than inputted value")
    print("4. Display records whose salary is in a particular range")
    print("5. Display records whose salary is greater than inputted value and deptno is inputted by user")
    print("6. Add a new record")
    print("7. Modify a record")
    print("8. Delete a record")
    print("9. Quit")
    ch=int(input("Enter your choice:"))
    if ch==1:
        SelectAll()
    elif ch==2:
        Selectspecific()
    elif ch==3:
        n=int(input("Enter the salary to display those records whose salary is greater than input value:"))   
        Select_salarynew(n)  
    elif ch==4:
        l=int(input("Enter lower limit salary:"))
        u=int(input("Enter upper limit salary:"))
        Select_salaryrange(l,u)
    elif ch==5:
        m=int(input("Enter the salary:"))
        n=input("Enter the deptno:")
        Selectemployee(m,n)
    elif ch==6:
        insertrecord()
    elif ch==7:
        modify()
    elif ch==8:
        deleterecord()
    elif ch==9:
        cleanup()

