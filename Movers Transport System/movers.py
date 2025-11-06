import tkinter as tk
import sqlite3 as db
import time
from tkinter import font
from tkinter import ttk
from PIL import Image,ImageTk
import random




user=[]
def can_b1(e):
	global state
	global can,can2
	global w,h
	global user_type
	global dashb,dashb_sel
	global vehicle,vehicles
	global date,distance
	global user
	global frame


	if state=="login":

		ws,hs=400,230
		x,y=(w-ws)/2, (h-hs)/2


		if x<=e.x<=x+ws/2:
			if y+hs-30<=e.y<=y+hs:
				
				global un,pw



				if un.get()=="" or pw.get()=="":
					message("Enter all fields!","#ee6b6e","#000000",can,w/2,y+230+40)
					return



				dbuser=db.connect('data/users.db')
				cur=dbuser.cursor()


				cur.execute("SELECT * FROM user")
				rows=cur.fetchall()

				for row in rows:

					if un.get()==row[1] and pw.get()==row[4]:

						user_type=row[-1]
											
						if user_type=="Client":

							dashb=["Book","My Bookings"]

						elif user_type=="Driver":

							dashb=["My Tasks"]

						dashb_sel=dashb[0]
						user=[row[0],row[1]]

						main()
						
						return

				message("Invalid Entry!","#ee6b6e","#000000",can,w/2,y+230+40)



				return

		if x+ws/2<=e.x<=x+ws:
			if y+hs-30<=e.y<=y+hs:

				create_account()


				return

	elif state=="create_account":



		ws,hs=400,340
		x,y=(w-ws)/2, (h-hs)/2


		if x<=e.x<=x+ws/2:
			if y+hs-30<=e.y<=y+hs:
				login()

				return

		if x+ws/2<=e.x<=x+ws:
			if y+hs-30<=e.y<=y+hs:
				
				global un2,email,contact,pw2,combo


				if un2.get()=="" or email.get()=="" or contact.get()=="" or pw2.get()=="" or combo.get()=="":
					message("Enter all fields!","#ee6b6e","#000000",can,w/2,y+340+40)
					return




				dbuser=db.connect('data/users.db')
				cur=dbuser.cursor()


				cur.execute("SELECT * FROM user")
				rows=cur.fetchall()

				for row in rows:

					if row[1].lower()==un2.get().lower():
						message("User Name exists!","#ee6b6e","#000000",can,w/2,y+340+40)
						return



				cur=dbuser.cursor()


				cur.execute("SELECT MAX(user_id) FROM user")
				rows=cur.fetchall()

				v=0
				for row in rows:
					v=row[0]
				if v==None:
					v=1
				else:
					v+=1


				cur.execute("INSERT INTO 	user VALUES("+str(v)+",'"+un2.get()+"','"+email.get()+"','"+contact.get()+"','"+pw2.get()+"','"+combo.get()+"')")

				dbuser.commit()

				login()
				message("Account Created Successfully!","#39fca7","#000000",can,w/2,(h-230)/2+230+40)
				
				

				return
	elif state=="main":


		#log out

		w-5-30,5

		if w-5-30<=e.x<=w-5:
			if 5<=e.y<=35:

				vehicle=None
				date.delete(0,tk.END)
				distance.delete(0,tk.END)

				date.place_forget()
				distance.place_forget()
				frame.place_forget()

				can["bg"]="#222222"
				login()

				return



		#dash board
		y=50
		for d in dashb:

			if 0<=e.x<=250:

				if y<=e.y<=y+50:

					dashb_sel=d



					vehicle=None
					date.delete(0,tk.END)
					distance.delete(0,tk.END)
					main()

					return
			y+=50



		# client

		if user_type=="Client":

			#Book

			if dashb_sel=="Book":


				#sel vehicle
				for v in vehicles:

					if v[0]<=e.x<=v[0]+200:
						if v[1]<=e.y<=v[1]+200:

							vehicle=v[-1]


							main()
							return

				ww,hh=750,500
				x,y=250+((w-250)-ww)/2,(h-hh)/2

				if x<=e.x<=x+ww/2:
					if y+hh-30<=e.y<=y+hh:

						vehicle=None
						date.delete(0,tk.END)
						distance.delete(0,tk.END)

						main()
						date.focus_set()
						return

				if x+ww/2<=e.x<=x+ww:
					if y+hh-30<=e.y<=y+hh:
						
						if vehicle==None or date.get()=="" or distance.get()=="":
							message("Fill all fields!","#ee6b6e","#000000",can,250+(w-250)/2,y+500+40)
							return


						try:
							v=float(distance.get())
						except:
							message("Incorrect value for distance!","#ee6b6e","#000000",can,250+(w-250)/2,y+500+40)
							return						


						drivers=[]



						dbuser=db.connect('data/users.db')
						cur=dbuser.cursor()


						cur.execute("SELECT * FROM user")
						rows=cur.fetchall()

						for row in rows:
							if row[-1]=="Driver":
								drivers.append(row[0])



						d=drivers[random.randint(0,len(drivers)-1)]




						dbbooks=db.connect('data/bookings.db')
						cur=dbbooks.cursor()


						cur.execute("SELECT MAX(id) FROM books")
						rows=cur.fetchall()

						v=0
						for row in rows:
							v=row[0]
						if v==None:
							v=1
						else:
							v+=1

						if vehicle=="Van":

							# 200 per Km

							price=int(float(distance.get())*200)
						elif vehicle=="Pick Up":

							# 400 per Km

							price=int(float(distance.get())*400)

						elif vehicle=="Lorry":

							# 700 per Km

							price=int(float(distance.get())*700)

						cur.execute("INSERT INTO 	books VALUES("+str(v)+","+str(user[0])+","+str(d)+",'"+date.get()+"','"+vehicle+"',"+str(price)+")")

						dbbooks.commit()


						vehicle=None
						date.delete(0,tk.END)
						distance.delete(0,tk.END)

						main()
						date.focus_set()


						message("Booking Successfull!","#39fca7","#000000",can,250+(w-250)/2,y+500+40)

						return
		elif user_type=="Driver":
			pass



user_type=None
dashb=None
dashb_sel=None

vehicles=[]
vehicle=None

def main():
	global can,user_type
	global state
	global un,pw
	global w,h
	global dashb,dashb_sel
	global van,pick_up,lorry
	global date,distance
	global can2
	global user
	global vehicle,vehicles
	global logout
	global frame


	state="main"

	un.place_forget()
	pw.place_forget()


	can.delete("all")
	can["bg"]="#ffffff"


	can.create_text(w-10-30-20,5+15,text=user[-1],font=("FreeMono",20),fill="#000000",anchor="e")
	can.create_image(w-5-30,5,image=logout,anchor="nw")


	can.create_rectangle(0,0, 250,h,fill="#000000",outline="#000000")

	y=50


	for d in dashb:
		col="#ffffff"

		if d==dashb_sel:
			can.create_rectangle(0,y,250,y+50,fill="#ffffff",outline="#ffffff")
			col="#000000"

		can.create_text(20,y+25,text=d,font=("FreeMono",20),fill=col,anchor="w")
		y+=50


	if user_type=="Client":

		if dashb_sel=="Book":

			frame.place_forget()

			ww,hh=750,500
			can.create_rectangle(250+((w-250)-ww)/2,(h-hh)/2, 250+((w-250)-ww)/2+ww,(h-hh)/2+hh,
				fill="#eeeeee",outline="#000000")



			x,y=250+((w-250)-ww)/2,(h-hh)/2


			sz=200



			x_=(ww-sz*3)/4


			ar=[van,pick_up,lorry]
			ar2=["Van","Pick Up","Lorry"]

			vehcles=[]

			for c in range(3):

				if vehicle==ar2[c]:

					can.create_rectangle(x+x_-4,y+50-4, x+x_+sz+4,y+50+sz+4,fill="#ffffff",outline="#000000",width=2)

				can.create_image(x+x_,y+50,image=ar[c],anchor="nw")

				can.create_text(x+x_+sz/2,y+50+30+sz,text=ar2[c],fill="#000000",font=("FreeMono",13))

				vehicles.append([x+x_,y+50,ar2[c]])

				x_+=(ww-sz*3)/4+sz


			can.create_text(x+(ww-sz*3)/4,y+50+200+100, text="Date (DD/MM/YY)",fill="#000000",font=("FreeMono",13),
				anchor="w")
			can.create_rectangle(x+(ww-sz*3)/4+160-1,y+50+200+100-10-1, x+(ww-sz*3)/4+160-1+200+28,y+50+200+100-10-1+30-8,outline="#000000")
			date.place(in_=root,x=x+(ww-sz*3)/4+160,y=y+50+200+100-10)


			can.create_text(x+(ww-sz*3)/4,y+50+200+100+50, text="Distance (Km)",fill="#000000",font=("FreeMono",13),
				anchor="w")
			can.create_rectangle(x+(ww-sz*3)/4+160-1,y+50+200+100-10-1+50, x+(ww-sz*3)/4+160-1+200+28,y+50+200+100-10-1+30-8+50,outline="#000000")
			distance.place(in_=root,x=x+(ww-sz*3)/4+160,y=y+50+200+100-10+50)



			can.create_rectangle(x,y+hh-30,x+ww,y+hh,fill="#000000",outline="#000000")
			can.create_line(x+ww/2,y+hh-30, x+ww/2,y+hh,fill="#ffffff")

			can.create_text(x+ww/4,y+hh-15,text="Clear",font=("FreeMono",13),fill="#ffffff")
			can.create_text(x+ww-ww/4,y+hh-15,text="Submit",font=("FreeMono",13),fill="#ffffff")

			date.focus_set()

		elif dashb_sel=="My Bookings":



			ww,hh=800,530
			x,y=250+((w-250)-ww)/2,(h-hh)/2

			title=["Date","Driver","Vehicle","Price"]

			can.create_rectangle(x-1,y, x+ww,y+hh,fill="#000000",outline="#000000")

			
			xx=ww/4
			x_=x+xx/2
			for t in title:
				can.create_text(x_,y+15,text=t,font=("FreeMono",13),fill="#ffffff")

				if not t=="Price":
					can.create_line(x_+xx/2,y,x_+xx/2,y+30,fill="#ffffff")
				x_+=xx


			can2["width"]=ww-6
			can2["height"]=hh-30


			frame.place(in_=root,x=x,y=y+30)



			my_bookings=[]

			dbuser=db.connect('data/bookings.db')
			cur=dbuser.cursor()


			cur.execute("SELECT * FROM books")
			rows=cur.fetchall()

			for row in rows:

				if row[1]==user[0]:

					date_=row[3]

					dbuser=db.connect('data/users.db')
					cur=dbuser.cursor()


					cur.execute("SELECT * FROM user WHERE user_id="+str(row[2])+" ")

					driver=cur.fetchall()[0][1]

					#driver=
					vehicle=row[4]
					price=row[-1]

					my_bookings.append([date_,driver,vehicle,price])

			can2.delete("all")
			can2["bg"]="#ffffff"

			y=0
			st=0
			p=-1
			for b in range(len(my_bookings)):

				if st==0:
					col="#ffffff"
				elif st==1:
					col="#eeeeee"


				can2.create_rectangle(0,y,int(can2["width"]),y+30,fill=col,outline=col)



				xx=ww/4
				x_=xx/2

				for i in my_bookings[p]:
					can2.create_text(x_,y+15,text=i,font=("FreeMono",13),fill="#000000")

					x_+=xx

				if st==0:
					st=1
				elif st==1:
					st=0



				y+=30
				p-=1


			xx=ww/4
			x_=xx

			for _ in range(3):

				can2.create_line(x_,0,x_,y,fill="#000000")

				x_+=xx
			can2.create_line(0,y,int(can2["width"]),y,fill="#000000")

			if len(my_bookings)==0:

				can2.create_text(int(can2["width"])/2,int(can2["height"])/2,text="No Record",
					font=("FreeMono",25),fill="#000000")


			if y>int(can2["height"]):
				can2["scrollregion"]=(0,0,int(can2["width"]),y)
			else:
				can2["scrollregion"]=(0,0,int(can2["width"]),int(can2["height"]))

			can2.focus_set()


	if user_type=="Driver":
		if dashb_sel=="My Tasks":

			ww,hh=800,530
			x,y=250+((w-250)-ww)/2,(h-hh)/2

			title=["Date","Client","Vehicle","Price"]

			can.create_rectangle(x-1,y, x+ww,y+hh,fill="#000000",outline="#000000")

			
			xx=ww/4
			x_=x+xx/2
			for t in title:
				can.create_text(x_,y+15,text=t,font=("FreeMono",13),fill="#ffffff")

				if not t=="Price":
					can.create_line(x_+xx/2,y,x_+xx/2,y+30,fill="#ffffff")
				x_+=xx


			can2["width"]=ww-6
			can2["height"]=hh-30


			frame.place(in_=root,x=x,y=y+30)



			my_bookings=[]

			dbuser=db.connect('data/bookings.db')
			cur=dbuser.cursor()


			cur.execute("SELECT * FROM books")
			rows=cur.fetchall()

			for row in rows:

				if row[2]==user[0]:

					date_=row[3]

					dbuser=db.connect('data/users.db')
					cur=dbuser.cursor()


					cur.execute("SELECT * FROM user WHERE user_id="+str(row[1])+" ")

					client=cur.fetchall()[0][1]

					#driver=
					vehicle=row[4]
					price=row[-1]

					my_bookings.append([date_,client,vehicle,price])

			can2.delete("all")
			can2["bg"]="#ffffff"

			y=0
			st=0
			p=-1
			for b in range(len(my_bookings)):

				if st==0:
					col="#ffffff"
				elif st==1:
					col="#eeeeee"


				can2.create_rectangle(0,y,int(can2["width"]),y+30,fill=col,outline=col)



				xx=ww/4
				x_=xx/2

				for i in my_bookings[p]:
					can2.create_text(x_,y+15,text=i,font=("FreeMono",13),fill="#000000")

					x_+=xx

				if st==0:
					st=1
				elif st==1:
					st=0



				y+=30
				p-=1


			xx=ww/4
			x_=xx

			for _ in range(3):

				can2.create_line(x_,0,x_,y,fill="#000000")

				x_+=xx
			can2.create_line(0,y,int(can2["width"]),y,fill="#000000")


			if len(my_bookings)==0:

				can2.create_text(int(can2["width"])/2,int(can2["height"])/2,text="No Record",
					font=("FreeMono",25),fill="#000000")



			if y>int(can2["height"]):
				can2["scrollregion"]=(0,0,int(can2["width"]),y)
			else:
				can2["scrollregion"]=(0,0,int(can2["width"]),int(can2["height"]))

m1=None
m2=None
m3=None
st=None

def message(txt,col1,col2,c,x,y):
	global m1,m2,m3
	global st


	c.delete(m1)
	c.delete(m2)

	l=get_text_length(c, txt, "FreeMono", 13) 

	m1=can.create_rectangle(x-l/2-10,y-15, x+l/2+10,y+15, fill=col1,outline=col1)
	m2=can.create_text(x,y,text=txt,font=("FreeMono",13),fill=col2)

	m3=c
	st=time.time()


def login():
	global w,h
	global can
	global un,pw
	global un2,email,contact,pw2,combo
	global state

	state="login"

	un2.place_forget()
	email.place_forget()
	contact.place_forget()
	pw2.place_forget()
	combo.place_forget()

	ws,hs=400,230

	can.delete("all")

	x,y=(w-ws)/2, (h-hs)/2


	un.delete(0,tk.END)
	pw.delete(0,tk.END)



	can.create_rectangle(x,y, x+ws,y+hs, fill="#ffffff", outline="#ffffff")


	
	can.create_text(x+30,y+50,text="User Name",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1, x+140-1+200+28,y+50-15+4-1+30-8,outline="#000000")
	un.place(in_=root,x=x+140,y=y+50-15+4)


	can.create_text(x+30,y+50+50,text="Password",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1+50, x+140-1+200+28,y+50-15+4-1+30-8+50,outline="#000000")
	pw.place(in_=root,x=x+140,y=y+50-15+4+50)




	can.create_rectangle(x,y+hs-30,x+ws,y+hs,fill="#000000",outline="#000000")

	can.create_line(x+ws/2,y+hs-30, x+ws/2,y+hs, fill="#ffffff")

	can.create_text(x+ws/4,y+hs-15, text="Login",font=("FreeMono",13),fill="#ffffff")
	can.create_text(x+ws-ws/4,y+hs-15, text="Sign Up",font=("FreeMono",13),fill="#ffffff")

	un.focus_set()


def create_account():

	global w,h
	global can
	global un,pw
	global un2,email,contact,pw2,combo
	global state

	state="create_account"


	un.place_forget()
	pw.place_forget()


	ws,hs=400,340
	x,y=(w-ws)/2, (h-hs)/2

	can.delete("all")

	un2.delete(0,tk.END)
	email.delete(0,tk.END)
	contact.delete(0,tk.END)
	pw2.delete(0,tk.END)
	combo.set("")



	can.create_rectangle(x,y, x+ws,y+hs, fill="#ffffff", outline="#ffffff")

	can.create_text(x+30,y+50,text="User Name",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1, x+140-1+200+28,y+50-15+4-1+30-8,outline="#000000")
	un2.place(in_=root,x=x+140,y=y+50-15+4)

	can.create_text(x+30,y+50+50,text="Email",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1+50, x+140-1+200+28,y+50-15+4-1+30-8+50,outline="#000000")
	email.place(in_=root,x=x+140,y=y+50-15+4+50)


	can.create_text(x+30,y+50+50*2,text="Contact",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1+50*2, x+140-1+200+28,y+50-15+4-1+30-8+50*2,outline="#000000")
	contact.place(in_=root,x=x+140,y=y+50-15+4+50*2)


	can.create_text(x+30,y+50+50*3,text="Password",font=("FreeMono",13),fill="#000000",anchor="w")
	can.create_rectangle(x+140-1,y+50-15+4-1+50*3, x+140-1+200+28,y+50-15+4-1+30-8+50*3,outline="#000000")
	pw2.place(in_=root,x=x+140,y=y+50-15+4+50*3)




	can.create_text(x+30,y+50+50*4,text="User Type",font=("FreeMono",13),fill="#000000",anchor="w")
	combo.place(in_=root,x=x+140,y=y+50-15+4+50*4)



	can.create_rectangle(x,y+hs-30,x+ws,y+hs,fill="#000000",outline="#000000")

	can.create_line(x+ws/2,y+hs-30, x+ws/2,y+hs, fill="#ffffff")


	can.create_text(x+ws/4,y+hs-15, text="Cancel",font=("FreeMono",13),fill="#ffffff")
	can.create_text(x+ws-ws/4,y+hs-15, text="Create",font=("FreeMono",13),fill="#ffffff")

	un2.focus_set()







def get_text_length(canvas, text, font_name, font_size):
    # Create a tkinter font object with the given font name and size
    text_font = font.Font(family=font_name, size=font_size)

    # Measure the width of the text in pixels
    text_width = text_font.measure(text)
    return text_width 


def timer():

	global st

	if not st==None:

		if time.time()>st+3:

			m3.delete(m1)
			m3.delete(m2)

			st=None


	root.after(1,timer)


van,pick_up,lorry=None,None,None
logout=None
def load_im():
	global van,pick_up,lorry,logout

	van=ImageTk.PhotoImage(file="data/van.png")
	pick_up=ImageTk.PhotoImage(file="data/pick_up.png")
	lorry=ImageTk.PhotoImage(file="data/lorry.png")
	logout=ImageTk.PhotoImage(file="data/logout.png")

state=None

root=tk.Tk()
w,h=root.winfo_screenwidth()-20,root.winfo_screenheight()-90

root.title("Movers Transport System")
root.geometry(str(w)+"x"+str(h)+"+0+0")


can=tk.Canvas(width=w,height=h,bg="#222222",relief="flat",highlightthickness=0,border=0)
can.bind("<Button-1>",can_b1)


can.place(in_=root,x=0,y=0)


def un_return(e):
	global pw

	pw.focus_set()


un=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")
un.bind("<Return>",un_return)


pw=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000",show="*")




def un2_return(e):
	global email

	email.focus_set()

def email_return(e):
	global contact

	contact.focus_set()

def contact_return(e):
	global pw2

	pw2.focus_set()

un2=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")
un2.bind("<Return>",un2_return)

email=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")
email.bind("<Return>",email_return)


contact=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")

contact.bind("<Return>",contact_return)

pw2=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000",show="*")


combo = ttk.Combobox(values=["Client","Driver"],width=23,state="readonly",font=("FreeMono",13))



def date_return(e):
	global distance

	distance.focus_set()

date=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")
date.bind("<Return>",date_return)

distance=tk.Entry(bg="#ffffff",width=25,relief="flat",highlightthickness=0,border=0,
	font=("FreeMono",13),fg="#000000")

def on_mousewheel(e):
	global can2

	if int(can2["scrollregion"].split(" ")[-1])>int(can2["height"]):
		can2.yview_scroll(int(-1*(e.delta/120)), "units")



style=ttk.Style()
style.element_create("My.Vertical.TScrollbar.trough", "from", "clam")
style.element_create("My.Vertical.TScrollbar.thumb", "from", "clam")
style.element_create("My.Vertical.TScrollbar.grip", "from", "clam")

style.layout("My.Vertical.TScrollbar",
   [('My.Vertical.TScrollbar.trough',
     {'children': [('My.Vertical.TScrollbar.thumb',
                    {'unit': '1',
                     'children':
                        [('My.Vertical.TScrollbar.grip', {'sticky': ''})],
                     'sticky': 'nswe'})
                  ],
      'sticky': 'ns'})])


style.configure("My.Vertical.TScrollbar", gripcount=0, background="#000000",
                troughcolor='#ffffff', borderwidth=0, bordercolor='#ffffff',
                lightcolor='#ffffff',relief="flat", darkcolor='#ffffff',
                arrowsize=6)





frame=tk.Frame(width=750,height=500,bg="#ffffff")

can2=tk.Canvas(frame,width=750-6,height=500,bg="#eeeeee",relief="flat",highlightthickness=0,border=0)
can2["scrollregion"]=(0,0,int(can2["width"]),int(can2["height"]))
can2.bind("<MouseWheel>",on_mousewheel)

can2.pack(side=tk.LEFT)


sb=ttk.Scrollbar(frame,orient=tk.VERTICAL,style="My.Vertical.TScrollbar")
sb.config(command=can2.yview)

can2.config(yscrollcommand=sb.set)
sb.pack(side=tk.LEFT,fill=tk.Y)




try:
	dbuser=db.connect('data/users.db')
	cur=dbuser.cursor()	
	cur.execute("""CREATE TABLE user(
		user_id INT,
		name VARCHAR(255),
		email VARCHAR(255),
		contact VARCHAR(255),
		password VARCHAR(255),
		type VARCHAR(255));""")

	dbuser.close()
except:
	pass





try:
	dbbooks=db.connect('data/bookings.db')
	cur=dbbooks.cursor()	
	cur.execute("""CREATE TABLE books(
		id INT,
		client_id INT,
		driver_id INT,
		date_ VARCHAR(255),
		vehicle VARCHAR(255),
		price INT);""")

	dbbooks.close()
except:
	pass






load_im()
login()
timer()
root.mainloop()