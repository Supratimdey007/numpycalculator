import numpy as np
from organisation import IntArray
import matplotlib.pyplot  as plt
def file_handling():
    data = []
    with open('company.txt', 'r') as file:
        lines = file.readlines()[2:]

        for line in lines:
            values = [val.strip() for val in line.split('|')]

            employees = int(values[3])
            founded_year = int(values[6])

            data.append([employees, founded_year])

    return np.array(data, dtype=int)

def main():
    data_frame = file_handling()
    print(data_frame)
    print(type(data_frame))

    branch = IntArray(data_frame)   # Passing Full array
    branch.display()
    branch.salary()
    branch.plot()

    print(f"Number of dimensions: {data_frame.ndim}")

main()
