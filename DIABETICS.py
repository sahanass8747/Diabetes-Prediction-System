import tkinter as tk
import tkinter.messagebox
import pandas as pd
from tkinter import *

 
import mysql.connector as mysql


import tkinter.filedialog
from tkinter import ttk


from PIL import ImageTk,Image  

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from pandas import DataFrame
import matplotlib.pyplot as plt

       
       
class Test():
   def __init__(self):
       self.root = tk.Tk()
       self.root.geometry("1000x667+10+10");
       self.root.title(" Diabetes Disease Prediction System ")
       self.root.configure(bg="green")
       self.canvas = tk.Canvas(self.root, width =1000, height = 667)  
       self.canvas.place(x=0,y=0);


       self.img1 = ImageTk.PhotoImage(Image.open("img2.jpg"))  



       b1 = tk.Button(self.root,image=self.img1,width=1000,height=667,bg="green",fg="white",relief="raised",font=("Comic Sans Ms",14,"bold"),command=self.createNewWindow)
       b1.place(x=0,y=0) 
       
       self.root.mainloop()
       
   def createNewWindow(self):
       self.root.destroy()
       app=predi();
       

   def exit(self):
       self.root.destroy()        



class Myform:
    def __init__(self):
        self.f=tk.Tk();
        self.f.geometry("1000x700+100+10");
        self.f.configure(bg="pink");
        self.f.title("Diabetes Disease Prediction Form");


        l1=tk.Label(self.f,text=" Diabetes Disease Prediction System   ",font=("Times New roman",25,"bold"))
        l1.place(x=130,y=10); 
        
        l1=tk.Label(self.f,text="Enter AGE:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l1.place(x=90,y=150); 
        
        self.t1=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t1.place(x=300,y=150);
        
        l2=tk.Label(self.f,text="Enter GENDER:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l2.place(x=90,y=220); 
        
        self.t2=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t2.place(x=300,y=220);
        
        l3=tk.Label(self.f,text="HYPERTENSION:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l3.place(x=90,y=290); 
        
        self.t3=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t3.place(x=300,y=290);
        
        l4=tk.Label(self.f,text="HEART DISEASE:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l4.place(x=90,y=360); 
        
        self.t4=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t4.place(x=300,y=360);
        
        l5=tk.Label(self.f,text="BLOOD PRESSURE:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l5.place(x=90,y=430); 
        
        self.t5=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t5.place(x=300,y=430);
        
        l6=tk.Label(self.f,text="SKIN THICKNESS:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l6.place(x=90,y=500); 
        
        self.t6=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t6.place(x=300,y=500);
        
        l7=tk.Label(self.f,text="INSULIN:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l7.place(x=550,y=150); 
        
        self.t7=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t7.place(x=740,y=150);
        
        l8=tk.Label(self.f,text="BMI:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l8.place(x=550,y=220); 
        
        self.t8=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t8.place(x=740,y=220);
        
        l9=tk.Label(self.f,text="HBA1C:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l9.place(x=550,y=290); 
        
        self.t9=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t9.place(x=740,y=290);
        
        l10=tk.Label(self.f,text="GLUCOSE:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l10.place(x=550,y=360); 
        
        self.t10=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t10.place(x=740,y=360);
        
        l11=tk.Label(self.f,text="DPF:",font=("Algerian",14,"bold"),fg="blue",bg="#ffffff")
        l11.place(x=550,y=430); 
        
        self.t11=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t11.place(x=740,y=430);
        
        
        self.t12=tk.Entry(self.f,width=14,font=("Times New Roman",14,"bold")); 
        self.t12.place(x=740,y=500);
        
        
        
        
        b1=tk.Button(self.f,text="Check",width=16,height=1,font=("Algerian",14,"bold"),bg="aquamarine",command=self.logincheck)
        b1.place(x=260,y=600)
        
        b2=tk.Button(self.f,text="Back",width=16,height=1,font=("Algerian",14,"bold"),bg="aquamarine",command=self.Clear)
        b2.place(x=540,y=600)
        
        self.f.mainloop();

    def logincheck(self):

        age=self.t1.get()
        gen=self.t2.get()
        hyper=self.t3.get()
        hd=self.t4.get()
        bp=self.t5.get()
        skin=self.t6.get()
        insulin=self.t7.get()
        bmi=self.t8.get()
        hba=self.t9.get()
        glucose=self.t10.get()
        dpf=self.t11.get()

        if(age=="" or gen=="" or hyper=="" or hd=="" or bp=="" or skin=="" or insulin=="" or bmi=="" or hba=="" or glucose=="" or dpf==""):
            tk.messagebox.showinfo("Prediction","Please Enter All Fields")

        else:

            age=int(age)
            bp=int(bp)
            skin=int(skin)
            insulin=int(insulin)
            bmi=float(bmi)
            hba=float(hba)
            glucose=int(glucose)
            dpf=float(dpf)

            # Diabetes Prediction Using IF ELSE

            if(glucose>140 and hba>6.5 and bmi>30):
                tk.messagebox.showinfo("Prediction Result","Diabetes Positive")

            elif(glucose>120 and hba>6.0 and bmi>25):
                tk.messagebox.showinfo("Prediction Result","Chance of Diabetes")

            else:
                tk.messagebox.showinfo("Prediction Result","Diabetes Negative")


    def clear(self):

        self.t1.delete(0,tk.END)
        self.t2.delete(0,tk.END)
        self.t3.delete(0,tk.END)
        self.t4.delete(0,tk.END)
        self.t5.delete(0,tk.END)
        self.t6.delete(0,tk.END)
        self.t7.delete(0,tk.END)
        self.t8.delete(0,tk.END)
        self.t9.delete(0,tk.END)
        self.t10.delete(0,tk.END)
        self.t11.delete(0,tk.END)

        self.t1.focus_set()



    
           
    def Clear(self):
        self.f.destroy();
        predi();
        
class predi:
   def __init__(self):

       self.ananly = tk.Tk()
       self.ananly.geometry("1000x600+300+100");
       self.ananly.title(" Pancreatic Cancer Disease Prediction System ")
       self.ananly.configure(bg="#912388")
                          
       self.canvas = tk.Canvas(self.ananly, width = 1000, height = 600)  
       self.canvas.place(x=0,y=0);

       self.img1 = ImageTk.PhotoImage(Image.open("img1.jpg"))  
       l1 = tk.Label(self.ananly, image=self.img1,width=1000,relief="ridge",fg="#323223",font=("Comic Sans Ms",14,"bold"))
       l1.place(x=0,y=00)

     
       b1 = tk.Button(self.ananly,text=" TESTING BY FILE ",width=30,bg="green",fg="white",relief="groove",font=("Comic Sans Ms",12,"bold"),command=self.fe)
       b1.place(x=250,y=210)
       

       b4 = tk.Button(self.ananly, text=" TRAINING BY VALUES ",width=30,bg="green",fg="white",relief="groove",font=("Comic Sans Ms",12,"bold"),command=self.FI)
       b4.place(x=250,y=310)

       self.ananly.mainloop()
       
   def fe(self):
       self.ananly.destroy();
       Myform();
   def FI(self):
       self.ananly.destroy();
       browwin() 
       
  
    
  


class browwin:
    def __init__(self):
        self.f=tk.Tk();
        self.f.geometry("1000x667+10+10");
        self.f.configure(bg="#A6DFEE");
        self.f.title(" Diabetes Disease Prediction System ")
        self.f.configure(bg="green")
        self.canvas = tk.Canvas(self.f, width =985, height = 624)  
        self.canvas.place(x=0,y=0);
        

        self.img2 = ImageTk.PhotoImage(Image.open("img3.jpg")) 
        l22 = tk.Label(self.f, image=self.img2,width=985,relief="ridge",fg="#323223",font=("Comic Sans Ms",14,"bold"))
        l22.place(x=0,y=0)



              
        b1=tk.Button(self.f,text="SELECT THE FILE",width=25,height=1,bg="aquamarine",font=("Comic Sans Ms",14,"bold"),command=self.Load)
        b1.place(x=310,y=210)
        
                      

        self.f.mainloop();
        
        
    def Load(self):
        self.fname=tkinter.filedialog.askopenfilename();
        tk.messagebox.showinfo("File Browse"," Selecting File="+self.fname);
        self.t1 = tk.Label(self.f,text="",width=35,height=2,relief="raised",bg="#092193",fg="white",font=("Comic sans ms",16,"bold"))
        self.t1.place(x=310,y=310)
        self.t1.configure(text=self.fname); 
        
        b2=tk.Button(self.f,text="Read or Load Data",width=16,height=1,bg="magenta",font=("Comic Sans Ms",14,"bold"),command=self.Dataset)
        b2.place(x=380,y=420)
        
        
    def Dataset(self): 
        tk.messagebox.showinfo("File Browse"," Data is loading ="+self.fname);
        data=pd.read_csv(self.fname);
       # print(data);
        self.loading();
        

    def loading(self):
        
       tkinter.messagebox.showinfo(" Diabetes Disease Prediction System "," Data Loading Functio is Called...");
       
       fname=self.fname
       print("File Name="+fname)
       if(fname==""):       
           tkinter.messagebox.showinfo(" Diabetes Disease Prediction System"," Please Enter File Name....");
       else:
           tkinter.messagebox.showinfo(" Diabetes Disease Prediction System "," Data set of File="+fname+" is Loading ...Please Wait...");
           self.dataload()
           
           
    def dataload(self):
           fname=self.fname
           data=pd.read_csv(fname)

           data.columns=[col.lower() for col in data];  # Makes all columns To Lower Case
           n=data.shape
           #print(" Total Record=")
           max=n[0]
           #print(max)
           
           
           con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
           s = con.cursor() 

           s.execute("delete from ds1");
           con.commit()

           for i in range(max):
               rec=data.iloc[i]
               f1=str(rec[0])
               f2=str(rec[1])
               f3=str(rec[2])
               f4=str(rec[3])
               f5=str(rec[4])
               f6=str(rec[5])
               f7=str(rec[6])
               f8=str(rec[7])
               f9=str(rec[8])
               f10=str(rec[9])
               f11=str(rec[10])
               f12=str(rec[11])

               
               #print(f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18);
               sql="insert into ds1 values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
               s.execute(sql,(f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12));
               con.commit()
         
           print(" All Data Transfered And Stored in Data Base....");    
           tkinter.messagebox.showinfo(" diabetes  Prediction System "," All diabetes  Patients Data Transfered And Stored in Data Base....");
           self.f.destroy()
           app=Load();

     
     
class Load:
       def __init__(self):
           self.load = tk.Tk()
           self.load.geometry("1200x600+100+100");

           self.load.configure(bg="#812336")
           self.load.title(" Diabetes Disease Prediction System ")
         


           con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
           s = con.cursor()
           
           sql="select * from ds1"
           s.execute(sql);
           rows=s.fetchall()
           total=s.rowcount
           #print("\n Total Data Records=\t"+str(total));

           self.canvas = tk.Canvas(self.load, width = 1200, height = 60,bg="#232342")
           self.canvas.place(x=20,y=100);
           self.canvas.pack();

           l1 = tk.Label(self.canvas,text=" Patients Data Set Details ",width=50,relief="raised",bg="red",fg="white",font=("Comic Sans Ms",14,"bold"))
           l1.place(x=300,y=20)
           
     
           self.tv=ttk.Treeview(self.load,column=(1,2,3,4,5,6,7,8,9,10,11,12),show="headings",height="15")

           self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
           self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
           ttk.Style().configure("Treeview", background="#092193",foreground="white", fieldbackground="red",font=('Comic Sans Ms', 10,'bold'))
           self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
           self.tv.column('12', minwidth=150, stretch=False)

           self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
           self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
           self.tv.pack(expand=True, fill=tk.BOTH)
        
        
           self.tv.heading("#1",text="GENDER")
           self.tv.heading("#2",text="AGE")
           self.tv.heading("#3",text="HYPERTENSION")
           self.tv.heading("#4",text="	HEART DIEASE")
           self.tv.heading("#5",text="	SMOKING ")
           self.tv.heading("#6",text="BP")
           self.tv.heading("#7",text="SKIN THICKNESS")
           self.tv.heading("#8",text="	INSULIN")
           self.tv.heading("#9",text="BMI")
           self.tv.heading("#10",text="HBA") 
           self.tv.heading("#11",text="GLUCOSE")
           self.tv.heading("#12",text="DPF")

           for i in rows:
               self.tv.insert('','end',values=i)

           self.canvas1 = tk.Canvas(self.load, width = 1200, height = 60,bg="#232342")  
           self.canvas1.place(x=20,y=500);
           self.canvas1.pack();

           b1 = tk.Button(self.canvas1,text=" Analyse Data Set ",width=25,relief="raised",bg="blue",fg="white",font=("Times New roman",14,"bold"),command=self.dataload1)
           b1.place(x=500,y=14)

           self.load.mainloop()
     
       def dataload1(self):
           tkinter.messagebox.showinfo(" Diabetes Disease Prediction System "," The Process of Analyse and Prediction of Disease Begins");
           self.load.destroy();
           app=Analysis();
           
           
class Analysis:
   def __init__(self):

       self.ananly = tk.Tk()
       self.ananly.geometry("1000x667+10+10");
       self.ananly.title(" Diabetes Disease Prediction System ")
       self.ananly.configure(bg="#912388")
                          
       self.canvas = tk.Canvas(self.ananly, width = 1000, height = 667)  
       self.canvas.place(x=0,y=0);

       self.img1 = ImageTk.PhotoImage(Image.open("img1.jpg"))  
       l1 = tk.Label(self.ananly, image=self.img1,width=1000,relief="ridge",fg="#323223",font=("Comic Sans Ms",14,"bold"))
       l1.place(x=0,y=00)

     
       b1 = tk.Button(self.ananly,text=" Extract Featured Attribute  ",width=30,bg="green",fg="white",relief="groove",font=("Comic Sans Ms",12,"bold"),command=self.feaetr)
       b1.place(x=250,y=210)
       

       b4 = tk.Button(self.ananly, text=" Exit ",width=30,bg="green",fg="white",relief="groove",font=("Comic Sans Ms",12,"bold"),command=self.exit)
       b4.place(x=250,y=290)

       self.ananly.mainloop()

   def feaetr(self):

            tkinter.messagebox.showinfo(" Diabetes Disease Prediction System"," Extraction of Required Data from Oveall Data Set Information...")

            con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
            s = con.cursor()
            
            s.execute("delete from ds2");


            sql="select * from ds1";
            s.execute(sql);
            rows=s.fetchall()

            con.commit()

            for rec in rows:

                f1=str(rec[0])
                f2=str(rec[1])
                f3=str(rec[2])
                f4=str(rec[3])  
                f5=str(rec[4])  #
                f6=str(rec[5])
                f7=str(rec[6])
                f8=str(rec[7])
                f9=str(rec[8])
                f10=str(rec[9])
                f11=str(rec[10])
                f12=str(rec[11])


                
                
                print(f1,f2,f3,f4,f6,f7,f8,f9,f10,f11);
                sql="insert into ds2 values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                s.execute(sql,(f1,f2,f3,f4,f6,f7,f8,f9,f10,f11,f12));
                con.commit()
            total=s.rowcount
            print("\n Total Data Records=\t"+str(total));
            
            
            sql="select * from ds2";
            s.execute(sql);
            rows=s.fetchall()

            con.commit()


            self.canvas = tk.Canvas(self.ananly, width = 1200, height = 60,bg="#232342")
            self.canvas.place(x=20,y=100);
            self.canvas.pack();

            l1 = tk.Label(self.canvas,text=" Extracted Featured Attributes Details Of Diabetes Patients ",width=50,relief="raised",bg="red",fg="white",font=("Times New roman",14,"bold"))
            l1.place(x=250,y=20)

            self.tv=ttk.Treeview(self.ananly,column=(1,2,3,4,5,6,7,8,9,10,11),show="headings",height="15")

            self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
            self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
            ttk.Style().configure("Treeview", background="green",foreground="white", fieldbackground="aquamarine",font=('Times New roman', 10,'bold'))
            self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
            self.tv.column('11', minwidth=50, stretch=False)

            self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
            self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
            self.tv.pack(expand=True, fill=tk.BOTH)
         
            self.tv.heading("#1",text="GENDER")
            self.tv.heading("#2",text="AGE")
            self.tv.heading("#3",text="HYPERTENSION")
            self.tv.heading("#4",text="	HEART DIEASE")
            self.tv.heading("#5",text="BP")
            self.tv.heading("#6",text="SKIN THICKNESS")
            self.tv.heading("#7",text="	INSULIN")
            self.tv.heading("#8",text="BMI")
            self.tv.heading("#9",text="HBA") 
            self.tv.heading("#10",text="GLUCOSE")
            self.tv.heading("#11",text="DPF")


            for i in rows:
                self.tv.insert('','end',values=i)

            self.canvas1 = tk.Canvas(self.ananly, width = 1200, height = 60,bg="#232342")  
            self.canvas1.place(x=20,y=500);
            self.canvas1.pack();

            b1 = tk.Button(self.canvas1,text=" Predict diabetes  Patients  ",width=40,relief="raised",bg="red",fg="white",font=("Times New roman",14,"bold"),command=self.loading)
            b1.place(x=450,y=14)

            self.ananly.mainloop()
      
   def loading(self):
            self.ananly.destroy()
            app=Prediction()
            
   def prediction(self):
           self.ananly.destroy()
           app=Load()

   def exit(self):
            self.ananly.destroy()


class Prediction:
   def __init__(self):
       self.prediction = tk.Tk()
       self.prediction.geometry("1000x667+10+10");
       self.prediction.title(" Diabetes Disease Prediction System ")

       self.canvas = tk.Canvas(self.prediction, width=1000, height=667)
       self.canvas.place(x=100, y=150)

       self.img1 = ImageTk.PhotoImage(Image.open("img4.jpg"))
       b1 = tk.Button(self.prediction, image=self.img1, width=1000, bg="cyan", fg="yellow", relief="raised",
                      font=("Times New roman", 12, "bold"), command=self.croppred)
       b1.place(x=0, y=0)

       self.prediction.mainloop()

   def croppred(self):
    tkinter.messagebox.showinfo(" Diabetes Disease Prediction", " Disease Prediction Begins...")
    tkinter.messagebox.showinfo(" Diabetes Disease Prediction ", " Prediction of Diabetes Disease ...")

    con = mysql.connect(host="localhost", user="root", passwd="mj", database="diabetes", use_pure="True", charset='utf8')
    s1 = con.cursor()

    s1.execute("DELETE FROM disease")

    sql = "SELECT * FROM ds2"
    s1.execute(sql)
    rows = s1.fetchall()
    total = s1.rowcount
    print("\n Total Data Records =\t" + str(total))

    for row in rows:
        gen = str(row[0])
        age = float(row[1])
        hyper = float(row[2])
        HD = float(row[3])
        bp = float(row[4])
        skin = float(row[5])
        insulin = float(row[6])
        bmi = float(row[7])
        hba = float(row[8])       # HbA1c
        glucose = float(row[9])   # Glucose
        dpf = float(row[10])

        # ----------- CLASSIFY VALUES -----------
        if hba < 5.7:
            hba1 = "Low"
        elif hba < 6.5:
            hba1 = "Medium"
        else:
            hba1 = "High"

        if glucose < 100:
            glucose1 = "Low"
        elif glucose < 140:
            glucose1 = "Medium"
        else:
            glucose1 = "High"
            
        

               # ----------- STAGE PREDICTION -----------
        if (hba1 == "High") and (glucose1 == "High"):
            disease = "Diabetes is At 3rd Stage"

        elif ((hba1 == "High" and glucose1 == "Medium") or 
              (hba1 == "Medium" and glucose1 == "High") or
              (hba1 == "Medium" and glucose1 == "Medium")):
            disease = "Diabetes is At 2nd Stage"

        elif (hba1 == "Low") and (glucose1 == "Low") and (HD == 0) and (hyper == 0):
            disease = "Diabetes is Not At Present State"

        elif (age > 40) and ((hba1 == "Medium") or (glucose1 == "Medium")):
            disease = "Diabetes is At Beginning Stage"

        else:
            disease = "Possible Diabetes Risk"
            
        if(disease=='Diabetes is At 1st Stage' or disease=='Diabetes is At 2nd Stage' or disease=='Diabetes is At 3rd Stage' or disease=='Diabetes is At Beginning Stage' or disease=='Diabetes is Not At Present State'):
            disease1="1"
        else:
            disease1="0"
        # ----------- INSERT INTO TABLE -----------
        sql1 = "INSERT INTO disease VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)" 
        s1.execute(sql1, (gen, age, hyper, HD, bp, skin, insulin, bmi, hba1, glucose1, dpf, disease,disease1)) 
        con.commit()

    tkinter.messagebox.showinfo(" Diabetes Disease Prediction ","Diabetes Disease Prediction of a Patient Completed ....")
    self.prediction.destroy()
    app = Load2()


   def exit(self):
       self.prediction.destroy()
       app = Analysis()


class Load2:
   def __init__(self):
       self.load = tk.Tk()
       self.load.geometry("1200x600+100+100");
       self.load.configure(bg="#812336")
       self.load.title(" Diabetes Disease Prediction System ")
     


       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
       
       sql="select * from disease"
       s.execute(sql);
       rows=s.fetchall()
       total=s.rowcount
       print("\n Total Data Records=\t"+str(total));

       self.canvas = tk.Canvas(self.load, width = 1200, height = 60,bg="#232342")
       self.canvas.place(x=20,y=100);
       self.canvas.pack();

       l1 = tk.Label(self.canvas,text=" Diabetes DiseaseDisease Predicted Result Details ",width=60,relief="raised",bg="red",fg="white",font=("Times New roman",14,"bold"))
       l1.place(x=300,y=20)
       
 
       self.tv=ttk.Treeview(self.load,column=(1,2,3,4,5,6,7,8,9,10,11,12,13),show="headings",height="15")

       self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
       self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
       ttk.Style().configure("Treeview", background="#213473",foreground="white", fieldbackground="red",font=('Times New roman', 10,'bold'))
       self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
       self.tv.column('13', minwidth=150, stretch=False)

       self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
       self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
       self.tv.pack(expand=True, fill=tk.BOTH)
    
    
       self.tv.heading("#1",text="GENDER")
       self.tv.heading("#2",text="AGE")
       self.tv.heading("#3",text="HYPERTENSION")
       self.tv.heading("#4",text="	HEART DIEASE")

       self.tv.heading("#5",text="BP")
       self.tv.heading("#6",text="SKIN THICKNESS")
       self.tv.heading("#7",text="	INSULIN")
       self.tv.heading("#8",text="BMI")
       self.tv.heading("#9",text="HBA") 
       self.tv.heading("#10",text="GLUCOSE")
       self.tv.heading("#11",text="DPF")


       self.tv.heading("#12",text="Result")
       self.tv.heading("#13",text="Accuracy")

 
      
       for i in rows:
           self.tv.insert('','end',values=i)

       self.canvas1 = tk.Canvas(self.load, width = 1200, height = 60,bg="#232342")  
       self.canvas1.place(x=20,y=500);
       self.canvas1.pack();

       b1 = tk.Button(self.canvas1,text=" Analyse The Result ",width=25,relief="raised",bg="red",fg="white",font=("Times New roman",14,"bold"),command=self.dataload1)
       b1.place(x=500,y=16)
       
       
       import numpy as np
       import pandas as pd
       import matplotlib.pyplot as plt

       from sklearn.model_selection import train_test_split
       from sklearn.neighbors import KNeighborsClassifier
       from sklearn.metrics import confusion_matrix
       from sklearn.metrics import accuracy_score

       data=pd.read_csv("dia1.csv")
       n=data.shape;
       n=n[0];

       X=data.iloc[:,1:11]
       y=data.iloc[:,-1]

       X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.20,random_state=1234)

       print("\nthe training set\n")
       print(X_train)

       print("\nthe training set\n")
       print(y_train)
       print(y_train.shape)

       print("\nthe test set\n")
       print(X_test)
       print(X_test.shape)


       #print(X_train.value_counts())

       print(" KNN ALGORITHM ");

       knn=KNeighborsClassifier(n_neighbors=7,metric='euclidean')
       print(knn.fit(X_train,y_train))
       print(knn)

       y_predict1=knn.predict(X_test)
       print(y_predict1)

       cm=confusion_matrix(y_test,y_predict1)
       print(cm)
       knnacc=accuracy_score(y_test,y_predict1);
       print(knnacc)

       import seaborn as sns
       df_cm = pd.DataFrame(cm, columns=np.unique(y_test), index = np.unique(y_test))
       df_cm.index.name = 'Actual'
       df_cm.columns.name = 'Predicted'
       plt.figure(figsize = (10,7))
       sns.set(font_scale=1.4)#for label size
       sns.heatmap(df_cm, cmap="Blues", annot=True,annot_kws={"size": 16})


       X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.20,random_state=1234)

       print("\nthe training set\n")
       print(X_train)

       print("\nthe training set\n")
       print(y_train)
       print(y_train.shape)

       print("\nthe test set\n")
       print(X_test)
       print(X_test.shape)

       print(" DECISION TREE ALGORITHM ");

       from sklearn.tree import DecisionTreeClassifier
       classifier = DecisionTreeClassifier(criterion = 'entropy', random_state = 0)
       classifier.fit(X_train, y_train)

       # Predicting the Test set results
       y_pred = classifier.predict(X_test)
       #print(np.concatenate((y_pred.reshape(len(y_pred),1), y_test.reshape(len(y_test),1)),1))

       # Making the Confusion Matrix
       from sklearn.metrics import confusion_matrix, accuracy_score
       cm = confusion_matrix(y_test, y_pred)
       print(cm)

       from sklearn.metrics import accuracy_score
       deacc=accuracy_score(y_test, y_pred)
       print("accuracy=",deacc)

       import seaborn as sns
       df_cm = pd.DataFrame(cm, columns=np.unique(y_test), index = np.unique(y_test))
       df_cm.index.name = 'Actual'
       df_cm.columns.name = 'Predicted'
       plt.figure(figsize = (10,7))
       sns.set(font_scale=1.4)#for label size
       sns.heatmap(df_cm, cmap="Blues", annot=True,annot_kws={"size": 16})


       print(" \n Accuracy Of KNN")
       print(knnacc*100);

       print(" \n Accuracy Of Decision Tree")
       print("accuracy=",deacc*100)

       x=["KNN","DECISION TREE"]
       y=[]
       y.append(knnacc*100)
       y.append(deacc*100)

       plt.figure(figsize=[6,6])
       plt.bar(x,y,width=0.24);
       plt.legend(['Testing Accuracy', 'Testing Accuracy'],fontsize=18)
       plt.title('Accuracy Curves',fontsize=16)
       plt.show()


       


 
       self.load.mainloop()
 
   def dataload1(self):
       tkinter.messagebox.showinfo(" diabetes  Prediction System "," The Process of Analyse and Prediction of Disease Begins");
       self.load.destroy();
       app=classify();
       
class classify:
   def __init__(self):
       
       self.classify = tk.Tk()
       self.classify.geometry("1000x667+10+10");
       self.classify.title(" Diabetes Disease Prediction System ")
       self.classify.configure(bg="#912388")
                          
       self.canvas = tk.Canvas(self.classify, width = 1000, height = 667)  
       self.canvas.place(x=0,y=0);

       self.img5 = ImageTk.PhotoImage(Image.open("img5.jpg"))  
       l2 = tk.Label(self.classify, image=self.img5,width=1000,relief="groove",fg="#323223",font=("Times New roman",14,"bold"))
       l2.place(x=0,y=00)

       b1 = tk.Button(self.classify,text=" Diabetes Disease Classify By Stages ",width=30,height=1,bg="white",fg="magenta",relief="groove",font=("Times New roman",15,"bold"),command=self.diseaseclass)
       b1.place(x=350,y=120)
       
       b2 = tk.Button(self.classify,text=" Age ",width=30,height=1,bg="white",fg="red",relief="groove",font=("Times New roman",15,"bold"),command=self.age)
       b2.place(x=350,y=210)

       b3 = tk.Button(self.classify,text=" Exit ",width=30,height=1,bg="white",fg="darkblue",relief="groove",font=("Times New roman",15,"bold"),command=self.exit)
       b3.place(x=350,y=300)

       self.classify.mainloop()

   def diseaseclass(self):
       tkinter.messagebox.showinfo(" Diabetes Disease Disease Data Analysis "," Diabetes Disease Patient Data Analysis On Disease Stages ...")
       self.classify.destroy()
       app=DiseaseClass()
       
   def age(self):
       tkinter.messagebox.showinfo(" Diabetes Disease Data Analysis "," Diabetes Disease Patient Data Analysis On Age Group ...")
       self.classify.destroy()
       app=age()

   def exit(self):
       self.classify.destroy()
      

class age:
   def __init__(self):
       
       self.load = tk.Tk()
       self.load.geometry("700x400+250+100");
       self.load.configure(bg="#232342")
       self.load.title(" Diabetes Disease  Data Analysis Based on Age Group  ")
     

       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
       

       sql="select age,res from disease";
       s.execute(sql);
       rows=s.fetchall()
       total=s.rowcount
       print("\n Total Data Records=\t"+str(total));

       self.canvas = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")
       self.canvas.place(x=0,y=50);
       self.canvas.pack();

       l1 = tk.Label(self.canvas,text=" Diabetes Disease  Data Analysis Based on Age Group ",width=50,relief="raised",bg="darkred",fg="white",font=("Times New roman",14,"bold"))
       l1.place(x=50,y=20)
       
 
       self.tv=ttk.Treeview(self.load,column=(1,2),show="headings",height="10")

       self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
       self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
       ttk.Style().configure("Treeview", background="#768324",foreground="white", width="300" ,font=('Times New roman', 11,'bold'))
       self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
       self.tv.column('2', minwidth=100, stretch=False)

       self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
       self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
       self.tv.pack(expand=True, fill=tk.BOTH)
    
    

       self.tv.heading("#1",text="Age")
       self.tv.heading("#2",text="Result")
                     
       for i in rows:
           self.tv.insert('','end',values=i)

       self.canvas1 = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")  
       self.canvas1.place(x= 0,y=300);
       self.canvas1.pack();

       b2 = tk.Button(self.canvas1,text=" Classify Age Group ",width=45,relief="raised",bg="darkred",fg="white",font=("Times New roman",12,"bold"),command=self.graph)
       b2.place(x=260,y=12)

       b3 = tk.Button(self.canvas1,text=" Back  ",width=20,relief="raised",bg="aquamarine",fg="white",font=("Times New roman",12,"bold"),command=self.back)
       b3.place(x=30,y=12)


       self.load.mainloop()
      
   def graph(self):

       tkinter.messagebox.showinfo(" Diabetes Disease Data Data Analysis "," Diabetes Disease Data Processingn on Age Group Processing classification Begins ...")
       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes",use_pure= "True",charset='utf8')
       s = con.cursor()
 
       s.execute("delete from class");

       sql="select age,res from disease"
       s.execute(sql);
       rows=s.fetchall()
       total=s.rowcount
       print("\n Total Data Records=\t"+str(total));

       for rec in rows:

           age=float(rec[0])
           res=str(rec[1])
           
           if(age>10 and age<20):
               ageclass="Age(10-20) Class"
           elif(age>20 and age<30):
               ageclass="Age(20-30) Class"
           elif(age>30 and age<40):
               ageclass="Age(30-40) Class"
           elif(age>40 and age<50):
               ageclass="Age(40-50) Class"
           elif(age>50 and age<60):
               ageclass="Age(50-60) Class"
           else:
               ageclass="Age(>60) Class"
        
           sql="insert into class values(%s,%s)"
           s.execute(sql,(ageclass,res));
           con.commit()
           
           
       self.load.destroy()
       app=Age1()

            

   def back(self):
       self.load.destroy()
       app=classify

       
class Age1():
   def __init__(self):
       
       self.load = tk.Tk()
       self.load.geometry("700x400+250+100");
       self.load.configure(bg="#232342")
       self.load.title("Diabetes  diabetes  Disease  Data Analysis Based on Age Group  ")
     

       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
       

       sql="select age,count(*) from class group by age";
       s.execute(sql);
       rows=s.fetchall()
       total=s.rowcount
       print("\n Total Data Records=\t"+str(total));

       self.canvas = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")
       self.canvas.place(x=0,y=50);
       self.canvas.pack();

       l1 = tk.Label(self.canvas,text=" Diabetes Disease  Data Analysis Based on Age Group ",width=50,relief="raised",bg="darkred",fg="white",font=("cambria",14,"bold"))
       l1.place(x=50,y=20)
       
 
       self.tv=ttk.Treeview(self.load,column=(1,2),show="headings",height="5")

       self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
       self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
       ttk.Style().configure("Treeview", background="#768324",foreground="white", width="300" ,font=('cambria', 11,'bold'))
       self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
       self.tv.column('2', minwidth=100, stretch=False)
       self.tv.bind("<ButtonRelease-1>",self.selected)

       self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
       self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
       self.tv.pack(expand=True, fill=tk.BOTH)
    
    
       self.tv.heading("#1",text="Age")
       self.tv.heading("#2",text="No OF Patients")
                     
       for i in rows:
           self.tv.insert('','end',values=i)

       self.canvas1 = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")  
       self.canvas1.place(x= 0,y=300);
       self.canvas1.pack();

       b2 = tk.Button(self.canvas1,text=" Analyse using Graph  ",width=45,relief="raised",bg="darkred",fg="white",font=("cambria",12,"bold"),command=self.graph)
       b2.place(x=60,y=12)

       b3 = tk.Button(self.canvas1,text=" Back  ",width=20,relief="raised",bg="darkred",fg="white",font=("cambria",12,"bold"),command=self.back)
       b3.place(x=500,y=12)


       self.load.mainloop()
      
   def graph(self):
      # self.load.destroy()

       tkinter.messagebox.showinfo(" Diabetes Disease Data Analysis "," Diabetes Disease Data Analysis Using Graphical Representation ...")
       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
 
       s.execute("delete from graph");

       sql="select age,res,count(*) from class group by age,res order by age";
       s.execute(sql);
       rows=s.fetchall()

       for row in rows:
           age=str(row[0])
           res=str(row[1])
           cnt=int(row[2])
           sc=age+"-"+res;
           sql="insert into graph values(%s,%s)"
           s.execute(sql,(sc,cnt));
           con.commit()

       self.load.destroy()
       app=OverallAgeGraph88()
           


   def selected(self,a):
       print(" Item Clicke");
       self.data=self.tv.item(self.tv.selection())
       print(self.data)
       item=self.tv.selection()[0]
       print(item)
       self.age=str(self.tv.item(item)['values'][0])
       print(self.age)

       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
 
       s.execute("delete from graph");

       sql="select age,res,count(*) from class where age='"+self.age+"' group by age,res order by age";
       s.execute(sql);
       rows=s.fetchall()

       for row in rows:
           age=str(row[0])
           res=str(row[1])
           cnt=int(row[2])
           sc=age+"-"+res;
           sql="insert into graph values(%s,%s)"
           s.execute(sql,(sc,cnt));
           con.commit()

       self.load.destroy()
       app=OverallAgeGraph88()
 

   def back(self):
       self.load.destroy()
       app=classify





class OverallAgeGraph88():

    def __init__(self):

        # Main Window
        self.graph2 = tk.Tk()
        self.graph2.geometry("1600x1000+10+10")
        self.graph2.title("Graphical Representation of Data Analysis On Age Group Class")
        self.graph2.configure(bg="white")

        # ================= TOP HEADER =================
        self.canvas = tk.Canvas(
            self.graph2,
            width=1600,
            height=70,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack()

        # Title Label
        l1 = tk.Label(
            self.canvas,
            text="Diabetes Disease Data Analysis Based On Age Group Class",
            width=65,
            relief="raised",
            bg="darkred",
            fg="white",
            font=("cambria", 15, "bold")
        )
        l1.place(x=250, y=15)

        # Back Button
        b1 = tk.Button(
            self.canvas,
            text="Back",
            width=18,
            relief="raised",
            bg="darkblue",
            fg="white",
            font=("cambria", 12, "bold"),
            command=self.back
        )
        b1.place(x=1200, y=15)

        # ================= DATABASE CONNECTION =================
        con = mysql.connect(
            host="localhost",
            user="root",
            passwd="mj",
            database="diabetes",
            charset='utf8'
        )

        s = con.cursor()

        sql = "SELECT * FROM graph"
        s.execute(sql)
        rows = s.fetchall()

        # ================= DATAFRAME =================
        df = pd.DataFrame(rows)
        df.rename(columns={0: 'dc', 1: 'cnt'}, inplace=True)

        # Convert values
        dc = df['dc'].astype(str)
        cnt = df['cnt'].astype(float)

        # Graph Data
        data2 = {
            'dc': dc,
            'cnt': cnt
        }

        # ================= GRAPH CANVAS =================
        self.canvas1 = tk.Canvas(
            self.graph2,
            width=1300,
            height=750,
            bg="#918289"
        )
        self.canvas1.place(x=100, y=100)

        # ================= MATPLOTLIB GRAPH =================
        figure3 = plt.Figure(figsize=(12, 7), dpi=100)
        ax1 = figure3.add_subplot(111)

        df2 = DataFrame(data2, columns=['cnt', 'dc'])
        df2 = df2.groupby('dc').sum()

        # Horizontal Bar Graph
        df2.plot(
            kind='barh',
            ax=ax1,
            color='cyan',
            legend=False,
            fontsize=10
        )

        # Background Color
        ax1.set_facecolor("#312094")

        # Border Color
        ax1.spines['bottom'].set_color('red')
        ax1.spines['top'].set_color('red')
        ax1.spines['left'].set_color('red')
        ax1.spines['right'].set_color('red')

        # Tick Label Color
        ax1.tick_params(axis='x', colors='black', labelsize=10)
        ax1.tick_params(axis='y', colors='black', labelsize=10)

        # Graph Title
        ax1.set_title(
            'Disease Class Vs Total No Of Patients',
            fontsize=13,
            fontweight='bold'
        )

        # Axis Labels (same style as your old graph)
        ax1.set_xlabel(
            'Total Number Of Patients',
            fontsize=12,
            fontweight='bold'
        )

        ax1.set_ylabel(
            'Disease Class',
            fontsize=12,
            fontweight='bold'
        )

        # Label Colors (same as old graph)
        ax1.xaxis.label.set_color('red')
        ax1.yaxis.label.set_color('red')

        # Show Values on Bars
        for i in ax1.patches:
            ax1.text(
                i.get_width() + 0.2,
                i.get_y() + i.get_height() / 2,
                str(int(i.get_width())),
                fontsize=10,
                fontweight='bold'
            )

        # Fix label cutting
        figure3.subplots_adjust(left=0.30)

        # Display Graph
        bar1 = FigureCanvasTkAgg(figure3, self.canvas1)
        bar1.get_tk_widget().place(x=0, y=0)


        self.graph2.mainloop()



    def back(self):
       self.graph2.destroy();
       app=classify()
       


class DiseaseClass():
   def __init__(self):
       
       self.load = tk.Tk()
       self.load.geometry("900x600+250+100");
       self.load.configure(bg="#232342")
       self.load.title(" Diabetes Disease Data Analysis Based on Disease Class  ")
     

       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
       

       sql="select res,count(*) from disease group by res order by age";
       s.execute(sql);
       rows=s.fetchall()
       total=s.rowcount
       print("\n Total Data Records=\t"+str(total));

       self.canvas = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")
       self.canvas.place(x=0,y=50);
       self.canvas.pack();

       l1 = tk.Label(self.canvas,text=" Diabetes Disease Data Analysis Based on Disease Class ",width=70,relief="raised",bg="darkred",fg="white",font=("cambria",14,"bold"))
       l1.place(x=50,y=20)
       
 
       self.tv=ttk.Treeview(self.load,column=(1,2),show="headings",height="10")

       self.ysb = ttk.Scrollbar(self.tv, orient=tk.VERTICAL, command=self.tv.yview)
       self.xsb = ttk.Scrollbar(self.tv, orient=tk.HORIZONTAL, command=self.tv.xview)
       ttk.Style().configure("Treeview", background="#768324",foreground="white", width="300" ,font=('cambria', 11,'bold'))
       self.tv.configure(yscroll=self.ysb.set, xscroll=self.xsb.set)
       self.tv.column('2', minwidth=100, stretch=False)

       self.ysb.pack(anchor=tk.E, fill=tk.Y, side=tk.RIGHT)
       self.xsb.pack(anchor=tk.S, fill=tk.X, side=tk.BOTTOM)
       self.tv.pack(expand=True, fill=tk.BOTH)
    
    
       self.tv.heading("#1",text="Disease Class")
       self.tv.heading("#2",text=" Total Patient ")
                     
       for i in rows:
           self.tv.insert('','end',values=i)

       self.canvas1 = tk.Canvas(self.load, width = 700, height = 60,bg="#232342")  
       self.canvas1.place(x= 0,y=300);
       self.canvas1.pack();

       b2 = tk.Button(self.canvas1,text=" Analyse using Graph  ",width=45,relief="raised",bg="darkred",fg="white",font=("cambria",12,"bold"),command=self.graph)
       b2.place(x=60,y=12)

       b3 = tk.Button(self.canvas1,text=" Back  ",width=20,relief="raised",bg="darkred",fg="white",font=("cambria",12,"bold"),command=self.back)
       b3.place(x=550,y=12)


       self.load.mainloop()
      
   def graph(self):

       tkinter.messagebox.showinfo(" Diabetes Disease Data Analysis "," Diabetes Disease Data Analysis Using Graphical Representation ...")
       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor()
 
       s.execute("delete from graph");

       sql="select res,count(*) from disease group by res order by age";
       s.execute(sql);
       rows=s.fetchall()

       for row in rows:
           res=str(row[0])
           cnt=int(row[1])
           sc=res;
           sql="insert into graph values(%s,%s)"
           s.execute(sql,(sc,cnt));
           con.commit()

       self.load.destroy()
       app=OverallLocGraph88()

   def back(self):
       self.load.destroy()
       app=classify()
class OverallLocGraph88():
   def __init__(self):
       self.graph2= tk.Tk() 

       self.graph2.geometry("1600x1000+10+10")               
       self.graph2.title(" Graphical Representation of Data Analysis On Disease Class");                      

       self.canvas = tk.Canvas(self.graph2, width = 1200, height = 60)
       self.canvas.place(x=0,y=50);
       self.canvas.pack();

       l1 = tk.Label(self.canvas,text=" Diabetes Disease Data Analysis Based On Disease Stages ",width=50,relief="raised",bg="darkred",fg="white",font=("Times New roman",14,"bold"))
       l1.place(x=150,y=20)

       b1 = tk.Button(self.canvas,text=" Back  ",width=35,relief="raised",bg="darkblue",fg="white",font=("Times New roman",13,"bold"),command=self.back)
       b1.place(x=750,y=20)

       con = mysql.connect(host = "localhost",user = "root",passwd = "mj",database="diabetes ",use_pure= "True",charset='utf8')
       s = con.cursor() 

       sql="select * from graph";
       s.execute(sql);
       rows=s.fetchall()

       df = pd.DataFrame( [[ij for ij in i] for i in rows] )
       df.rename(columns={0: 'dc',1: 'cnt'}, inplace=True);

       dc=df['dc']
       dc=dc.values

       print(dc)

       for i in range(0, len(dc)): 
           dc[i] = str(dc[i])

       print("\n------------------\n")
       print(dc)
       print("\n------------------\n")


       cnt=df['cnt']
       cnt=cnt.values
       print(cnt)
       
       for i in range(0, len(cnt)): 
           cnt[i] = float (cnt[i])
    
       print("\n------------------\n")
       print(cnt)
       print("\n------------------\n")

       xx1=cnt
       print(xx1)

       yy1=dc
       print(yy1)

       data2 = {'cnt': xx1,
                'dc': yy1
                }
 

       self.canvas1 = tk.Canvas(self.graph2, width = 600, height =700,bg="aquamarine")
       self.canvas1.place(x=30,y=70);

       figure3 = plt.Figure(figsize=(10,7), dpi=100)
       ax1 = figure3.add_subplot(221)

   
       df2 = DataFrame(data2,columns=['cnt','dc'])
       df2 = df2[['cnt','dc']].groupby('dc').sum()
       df2.plot(kind='bar', legend=False, ax=ax1,color="magenta",fontsize=12)

       ax1.spines['bottom'].set_color('red')
       ax1.spines['top'].set_color('red')
       ax1.spines['left'].set_color('red')
       ax1.spines['right'].set_color('red')
       ax1.xaxis.label.set_color('red')
       ax1.yaxis.label.set_color('red')

       ax1.set_facecolor("#312094")
       ax1.set_title('Disease Class Vs Total No Of Patients',fontsize=10, fontweight='bold',pad=20)
       ax1.set_xlabel(' Disease Class ',fontsize=10, fontweight='bold')
       ax1.set_ylabel(' Total Number Of Patients ',fontsize=10, fontweight='bold')
        
       bar1 = FigureCanvasTkAgg(figure3, self.canvas1)
       bar1.get_tk_widget().place(x=0,y=0);


       self.canvas3 = tk.Canvas(self.graph2, width = 600, height =700,bg="pink")
       self.canvas3.place(x=700,y=70);

   
       figure4 = plt.Figure(figsize=(8, 7), dpi=100)  # Bigger size for clarity
       ax2 = figure4.add_subplot(111)

       # Data
       labels = dc
       sizes = cnt

       # Custom colors for better distinction
       colors = ["#FF9999", "#66B3FF", "#99FF99", "#FFCC99", "#C2C2F0", "#FFB3E6"]

       # Explode all slices slightly to avoid crowding
       explode = [0.08] * len(sizes)

       # Plot pie chart
       wedges, texts, autotexts = ax2.pie(sizes,labels=labels,colors=colors,autopct='%1.1f%%',startangle=140,explode=explode,shadow=True,textprops={'fontsize': 10, 'color': 'black'})

       # Make title bold and readable
       ax2.set_title('Percentage of Disease Stages', fontsize=14, fontweight='bold',pad=20)

       # Equal aspect ratio ensures pie is a circle
       ax2.axis('equal')

       # Add chart to canvas
       pie2 = FigureCanvasTkAgg(figure4, self.canvas3)
       pie2.get_tk_widget().pack()



       self.graph2.mainloop() 
   
   def back(self):
       self.graph2.destroy();
       app=classify()

Test()
