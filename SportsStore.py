from tkinter import*
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
mydb = mysql.connector.connect(host="localhost"  ,user="root", password="" ,database="sportstore")
mycursor = mydb.cursor()

root = Tk()
root.geometry('500x500')
root.title(" Sports Store Registration Form")
root.configure(bg='grey')

title = Label(root, text="REGISTRATION FORM",width=20,font=("bold", 20) , bg="cyan")
title.place(x=90,y=53)

name = Label(root, text="Name",width=20,font=("bold", 10))
name.place(x=80,y=130)
name_txt = Entry(root , width=30)
name_txt.place(x=300,y=130)

email = Label(root, text="Email",width=20,font=("bold", 10))
email.place(x=80,y=180)
email_txt = Entry(root , width=30)
email_txt.place(x=300,y=180)

phone = Label(root, text="Phone No", width=20, font=("bold", 10))
phone.place(x=80 , y=230)
phone_txt= Entry(root , width=30)
phone_txt.place(x=300 ,y=230)

city = Label(root, text="City" , width=20 , font=("bold" , 10))
city.place(x=80 , y=280)
city_txt = Entry(root, width=30)
city_txt.place(x=300 , y=280)

password=Label(root, text="Create Password" ,width=20 , font=("bold" , 10))
password.place(x=80 , y=330)
pass_txt = Entry(root,show="*",width=30)
pass_txt.place(x=300 , y=330)


def Register(event):
	Insert="Insert into user(Name,Email,PhoneNo,City,Password) values(%s,%s,%s,%s,%s)"
	Name=name_txt.get()
	Email=email_txt.get()
	PhoneNo=phone_txt.get()
	City=city_txt.get()
	Password=pass_txt.get()
	if (Name!="" and Email!="" and PhoneNo!="" and City!="" and Password!=""):
		Value=(Name,Email,PhoneNo,City,Password)
		mycursor.execute(Insert,Value)
		mydb.commit()
		messagebox.askokcancel("Information, Record Inserted")
		LoginPage()
		
	else:
		if (Name=="" and Email=="" and PhoneNo=="" and City=="" and Password==""):
				messagebox.askokcancel("Information", "New Entery Fill All Details")
		else:
       			messagebox.askokcancel("Information", "Some fields left blank")

        

def Clear(event):
	name_txt.delete(0 ,END)
	email_txt.delete(0, END)
	phone_txt.delete(0, END)
	city_txt.delete(0, END)
	pass_txt.delete(0, END)

def DirectLogin(event):
	LoginPage()



register=Button(root, text="Register" , width=10  , font=("bold" , 10) , bg="cyan")
register.place(x=70 , y= 380)
register.bind("<Button-1>",Register)

clear=Button(root, text="Clear" , width=10 , font=("bold" , 10 ) , bg="cyan")
clear.place(x=190 , y=380)
clear.bind("<Button-1>",Clear)

login=Button(root, text="Alreay Registered?" , font=("bold ", 10), bg="cyan")
login.place(x=310 , y=380)
login.bind("<Button-1>",DirectLogin)


def LoginPage():
			w=Tk()
			w.configure(bg='grey')
			w.geometry("500x500")
			w.title("Sports Store Login Form")

			title1 = Label(w, text="LOGIN FORM ",width=20,font=("bold", 20) , bg="cyan")
			title1.place(x=90,y=53)

			email1 = Label(w, text="Email",width=20,font=("bold", 10))
			email1.place(x=80,y=130)
			email1_txt = Entry(w , width=30)
			email1_txt.place(x=300,y=130)

			password1=Label(w, text=" Password" ,width=20 , font=("bold" , 10))
			password1.place(x=80 , y=180)
			pass1_txt = Entry(w,show="*", width=30)
			pass1_txt.place(x=300 , y=180)

			def Login(event):
				email_id=email1_txt.get()
				pass_1=pass1_txt.get()
				status=False
				cur=mydb.cursor()
				query="select * from user"
				cur.execute(query)
				rows=cur.fetchall()
				for row in rows:
					if (row[1]==email_id and row[4]==pass_1):
						status=True
						break
				if status:
					HomePage()

				else:
					messagebox.askokcancel("Wrong email or pass Try Again!")

			login1=Button(w, text="Login", width=15, font=("bold", 10))
			login1.place(x=210 , y=230)
			login1.bind("<Button-1>",Login)

			w.mainloop()



def HomePage():

	w1=Tk()
	w1.geometry("800x800")
	w1.title("Sports Store Home Page")
	w1.configure(bg='Cyan')

	title2=Label(w1, text="SPORTS STORE MANAGEMENT SYSTEM", bg="cyan" ,font=("bold", 25))
	title2.place(x=500 , y=0)

	option=Label(w1, text="What would you like to do?", font=(20) , bg="cyan")
	option.place(x=110 , y=40)



	

	def DisplayCat(event):
		w5=Tk()
		w5.geometry("900x900")
		w5.title("Display Catalogue")
		w5.configure(bg='grey')
		c=mydb.cursor()
		c.execute("Select * from items")
		s=ttk.Style()
		s.configure('Treeview',columnheight=100)
		tree=ttk.Treeview(w5)
		
		tree["columns"]=("Id","Name","Price","Quantity")
		
		tree.column("Id",width=100 , minwidth=100,anchor="center")
		tree.column("Name", width=150  ,minwidth=150, anchor="center")
		tree.column("Price", width=100  ,minwidth=100, anchor="center")
		tree.column("Quantity" ,width=100 ,minwidth=100 , anchor="center")

		tree.heading("Id",text="Id" , anchor="center" )
		tree.heading("Name",text="Name", anchor="center" )
		tree.heading("Price",text="Price", anchor="center" )
		tree.heading("Quantity",text="Quantity", anchor="center")

		i=0 
		for ro in c:
			tree.insert('', i, text="",values=(ro[0] ,ro[1] ,ro[2] ,ro[3]))
			i=i+1
		tree.grid()

		w5.mainloop()


	def AddItem(event):
		ItemAdd()


	def DeleteItem(event):
		ItemDelete()

	def BuyItem(event):
		Buy()


	dis_cat=Button(w1 , text="Display Item Catalogue" , font=("bold",15) ,bg="grey", width=30 , height=5)
	dis_cat.place(x=40 ,y=150)
	dis_cat.bind("<Button-1>",DisplayCat)

	add_item=Button(w1 , text="Add Item To Catalgue" , font=("bold",15), bg="grey" , width=30 , height=5)
	add_item.place(x=40 ,y=300)
	add_item.bind("<Button-1>",AddItem)

	del_item=Button(w1 , text="Delete Item From Catalogue" , font=("bold",15), bg="grey" , width=30 , height=5)
	del_item.place(x=40 ,y=450)
	del_item.bind("<Button-1>",DeleteItem)


	buy_item=Button(w1 , text="Buy Item " ,font=("bold",15), bg="grey" ,width=30 , height=5 )
	buy_item.place(x=40 , y=600)
	buy_item.bind("<Button-1>",BuyItem)
	
	w1.mainloop()



	

def ItemAdd():
	w3=Tk()
	w3.geometry("600x600")
	w3.configure(bg='Grey')
	w3.title("Add Item To Catalogue")

	id_item=Label(w3, text="Id of Item", font=("bold" ,10), width=20)
	id_item.grid(row=4 , column=6 , padx=5, pady=5)
	id_item_txt=Entry(w3, text="Text", width=20 ,borderwidth=3)
	id_item_txt.grid(row=4 , column=8, padx=5 , pady=5)

	add_item=Label(w3, text="Name of Item", font=("bold" ,10), width=20)
	add_item.grid(row=5 , column=6 , padx=5, pady=5)
	add_item_txt=Entry(w3, text="Text1", width=20 ,borderwidth=3)
	add_item_txt.grid(row=5 , column=8, padx=5 , pady=5)

	price_item=Label(w3, text="Price of Item", font=("bold" ,10), width=20)
	price_item.grid(row=6 , column=6 , padx=5, pady=5)
	price_item_txt=Entry(w3, text="Text2", width=20 ,borderwidth=3)
	price_item_txt.grid(row=6 , column=8, padx=5 , pady=5)

	qty_item=Label(w3, text="Quantity of Item", font=("bold" ,10), width=20)
	qty_item.grid(row=7 , column=6 , padx=5, pady=5)
	qty_item_txt=Entry(w3, text="Text3", width=20 ,borderwidth=3)
	qty_item_txt.grid(row=7 , column=8, padx=5 , pady=5)

	def Add(event):
		Insert1="Insert into items(Id,Name,Price,Quantity) values(%s,%s,%s,%s)"
		Id=id_item_txt.get()
		Name=add_item_txt.get()
		Price=price_item_txt.get()
		Quantity=qty_item_txt.get()
		if (Id!="" and Name!="" and Price!="" and Quantity!="" ):
			Value=(Id,Name,Price,Quantity)
			mycursor.execute(Insert1,Value)
			mydb.commit()
			messagebox.askokcancel("Item  Inserted")
		
		else:
			if (Id=="" and Name=="" and Price=="" and Quantity=="" ):
					messagebox.askokcancel( " Fill All Details")
			else:
	       			messagebox.askokcancel( "Some fields left blank")


		

	def Clear(event):
		id_item_txt.delete(0, END)
		add_item_txt.delete(0, END)
		price_item_txt.delete(0, END)
		qty_item_txt.delete(0, END)


	add=Button(w3, text="Add Item")
	add.grid(row=8,column=6)
	add.bind("<Button-1>",Add)

	clear=Button(w3, text="Clear")
	clear.grid(row=8 , column=8)
	clear.bind("<Button-1>",Clear)

	w3.mainloop()


def ItemDelete():
	w4=Tk()
	w4.geometry("600x600")
	w4.configure(bg='Grey')
	w4.title("Delete Item From Catalogue")

	id_items=Label(w4, text="Id of Item", font=("bold" ,10), width=20)
	id_items.grid(row=4 , column=6 , padx=5, pady=5)
	id_items_txt=Entry(w4, text="Text", width=20 ,borderwidth=3)
	id_items_txt.grid(row=4 , column=8, padx=5 , pady=5)

	def Delete(event):
		Id=id_items_txt.get()
		Delete="delete from items where Id='%s'"%(Id)
		if (Id!="" ):
			mycursor.execute(Delete)
			mydb.commit()
			messagebox.askokcancel("Item  Deleted")
		
		else:
			if (Id==""):
					messagebox.askokcancel( " Fill  Details")
			else:
	       			messagebox.askokcancel( " fields left blank")


	def Clear(event):
		id_items_txt.delete(0, END)
		


	del_item=Button(w4, text="Delete Item")
	del_item.grid(row=8 , column=6 , padx=5 , pady=5)
	del_item.bind("<Button-1>",Delete)

	clear_item=Button(w4, text="Clear")
	clear_item.grid(row=8 , column=8 , padx=5 , pady=5)
	clear_item.bind("<Button-1>",Clear)

	

	w4.mainloop()

def Buy():
	w6=Tk()
	w6.geometry("700x700")
	w6.configure(bg='grey')
	w6.title("Buy Item")

	item=Label(w6, text="Enter the Name of the item:", font=("bold", 10), width=20)
	item.grid(row=0 , column=1 , padx=5, pady=5)
	item_txt=Entry(w6, text="text1" )
	item_txt.grid(row=0 , column=2 , padx=5 , pady=5)

	qty=Label(w6, text="Enter the quantity of item:", font=("bold",10),width=20)
	qty.grid(row=2 , column=1 , padx=5 , pady=5)
	qty_txt=Entry(w6, text="text2" )
	qty_txt.grid(row=2 , column=2 , padx=5 , pady=5)

	bill_lb=Label(w6, text="Total Bill", font=("bold",10),width=20 )
	bill_lb.grid(row=5, column=1 , padx=5, pady=5)
	bill_txt=Entry(w6, text="text3")
	bill_txt.grid(row=5, column=2 , padx=5 , pady=5)


	def Bill(event):
		mydb=mysql.connector.connect(host="localhost", user="root", password="", database="sportstore")
		cur4=mydb.cursor()
		a=item_txt.get()
		b=int(qty_txt.get())
		query=f"Select * from items where Name='{a}' and Quantity >='{b}'" 
		cur4.execute(query)
		rows=cur4.fetchall()
		if rows:
			stock_price=f"select Price from items where Name='{a}'"
			cur4.execute(stock_price)
			stock_price=cur4.fetchone()

			stock_qty=f"Select Quantity from items where Name='{a}'"
			cur4.execute(stock_qty)
			stock_qty=cur4.fetchone()

			q=f" UPDATE items SET Quantity={stock_qty[0] - b} WHERE Name='{a}'"
			cur4.execute(q)

			mydb.commit()
			messagebox.showinfo("Sports Item Purchased Successfully")
			tot_bill=stock_price[0]*b
			bill_txt.insert(0,f"{tot_bill}")
		
		else:
			messagebox.showinfo("Item Not Available")

	def reset(event):
		item_txt.delete(0, END)
		qty_txt.delete(0, END)
		bill_txt.delete(0, END)


	bill=Button(w6, text="Bill")
	bill.grid(row=3, column=1 ,padx=5 , pady=5)
	bill.bind("<Button-1>",Bill)

	reset=Button(w6, text="Reset")
	reset.grid(row=3, column=2 , padx=5, pady=5)
	reset.bind("<Button-1>",reset)





	w6.mainloop()	

root.mainloop()

