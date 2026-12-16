# Write a program to create a text file and write some content to it, using file functions like open() and write().
with open("student_grades.txt", "w+") as file:
    file.write("\nBasanti: Nahi Nachegi\n")
    file.write("Gabbar: Kese Nahin nachegi\n")
    file.write("Veeru: Main Bhi Nahi Nachunga\n")
    file.write("Kalia: Tujhe kisne bola nachne ko\n")
    file.write("Jai: Bhag Basanti Bhag, ab to inn kuttoon ko Nachwaennenge\n")
    file.write("Thakur: Yeh kya dekhna pad raha hai\n")
    file.write("Thakur ke hath nihi milenge. Movie khatam, paisa hazzam, ghar jao\n")
    file.seek(0)
    Movie_dekho = file.read()
    print(Movie_dekho)
    file.close()