import matplotlib.pyplot as plt

class IntArray:
    def __init__(self, int_array):
        self.int_array = int_array

    def display(self):
        print(self.int_array)

    def salary(self):
        employees = self.int_array[:, 0]
        salary_per_employee = 7
        total_salary = employees * salary_per_employee
        print("Total salary:", total_salary)

    def plot(self):
        employees = self.int_array[:, 0]

        plt.plot(employees, marker='o')
        plt.xlabel("Company Index")
        plt.ylabel("Number of Employees")
        plt.title("Employees per Company")
        plt.show()
