import numpy as np
import pandas as pd
import matplotlib.pyplot as mat
import seaborn as sea



class BookStore:

    def load_data():

        FileName = input("Enter a File Name: ")

        try:

            df = pd.read_csv(FileName)
            print('Dataset Loaded Successfully !')

        except FileNotFoundError:
            
            print('File does not exists.')

    def Store():
        
        print('1 Add Book')
        print('2 Generate Report \n')

        choice = int(input('Enter your choice: '))

        if choice==1:

            title = input('Enter the book title: ')
            price = int(input('Enter the price of book: '))
            quantity = int(input("Enter the quantity of book: "))

            print('Book Added Successfully !')

        elif choice==2:
            
            print(df.info())
            print(df.describe())

            print('Report Generated Successfully !')


    def Clean():

        print('1. Find columns with missing value')
        print('2. Handle columns having missing value')

        choice = int(input('Enter your choice: '))

        if choice==1:

            print('--- Finding Missing Values ---')
            print(df.isnull().sum())

        if choice==2:

            print('--- Handling Dataset ---')

            c = input('Enter the column name: ')

            avg_c = df[c].mean()
            
            print(df[c].fillna(avg_c))

        else:

            print('Invalid Choice !')

    def Sales_Analysis_and_Visualization():

        print('-------------------------------------------------')

        top_selling = df.groupby('title')['total revenue'].sum().nlargest(5)
        top_selling

        top_selling.plot(kind='bar',edgecolor='black')
        mat.xlabel('Book Title')
        mat.ylabel('Total Revenue')
        mat.title('Top Selling Books')
        mat.show()

        mat.savefig('top selling books.png')

        print('-------------------------------------------------')

        top_genre = df.groupby('genre')['total revenue'].sum().nlargest(5)
        top_genre

        top_genre.plot(kind='bar',edgecolor='black')
        mat.xlabel('Book Genre')
        mat.ylabel('Total Revenue')
        mat.title('Top Selling Books Genre')
        mat.show()

        print('-------------------------------------------------')

        corr = df.corr(numeric_only=True)
        sea.heatmap(corr,annot=True)
        mat.show()
        

while True:

    print('--- BookStore Inventory and Analytics System --- \n')

    print('1. Load Dataset.')
    print('2. Inventory Management.')
    print('3. Data Loading and Cleaning.')
    print('4. Sales Analysis and Visualization.')
    print('5. Exit')
  

    choice = int(input('Enter your choice: '))

    if choice==1:

        BookStore.load_data()

    elif choice==2:

        BookStore.Store()

    elif choice==3:

        BookStore.Clean()

    elif choice==4:

        BookStore.Sales_Analysis_and_Visualization()

    elif choice==5:

        break

    else:

        print('Invalid choice !')

