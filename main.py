import tkinter
from tkinter import messagebox


def main():
    kg_text=bmi_entry.get()
    m_text=bmi_entry2.get()

    if not kg_text or not m_text:
        messagebox.showerror("Error", "Do not leave the boxes empty")
        return


    try:
        m = float(m_text)
        kg = float(kg_text)

        bmi = kg / (m ** 2)

        if bmi < 18.5:
            yorum = "İdeal Kilonun Altı (Zayıf)"
        elif 18.5 <= bmi < 25:
            yorum = "İdeal Kilo"
        elif 25 <= bmi < 30:
            yorum = "İdeal Kilo Üstü (Fazla Kilolu)"
        elif 30 <= bmi < 40:
            yorum = "İdeal Kilonun Çok Üstü (Obez)"
        else:
            yorum = "Morbid Obez"

        messagebox.showinfo("Success", f"Your bmi is:{bmi: .2f} {yorum}")

    except ValueError:
        messagebox.showerror("Error", "WRITE THE NUMBER")






ekran = tkinter.Tk()
ekran.title("vki hesaplama")
ekran.geometry("300x300")


bmi_label = tkinter.Label(ekran, text="Enter Your Weight(KG)")
bmi_label.pack(pady=10, padx=10)

bmi_entry = tkinter.Entry(ekran)
bmi_entry.pack(pady=10, padx=10)


bmi_label2 = tkinter.Label(ekran, text="Enter Your Height(m)")
bmi_label2.pack(pady=10, padx=10)

bmi_entry2 = tkinter.Entry(ekran)
bmi_entry2.pack(pady=10, padx=10)

bmi_button=tkinter.Button(text="Calculate",command=main)
bmi_button.pack(pady=10, padx=10)

finish_label = tkinter.Label(ekran)
finish_label.pack(pady=10, padx=10)






















ekran.mainloop()