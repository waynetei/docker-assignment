import pandas as pd

def main():
    data = pd.read_csv('data.csv')

    output_lines = []
    output_lines.append("Student Score Summary")
    output_lines.append("")
    output_lines.append("Number of students: " + str(len(data)))
    output_lines.append("Average math score: " + format(data["Math"].mean(), ".2f"))
    output_lines.append("Average science score: " + format(data["Science"].mean(), ".2f"))
    output_lines.append("Highest math score: " + str(data["Math"].max()))
    output_lines.append("Highest science score: " + str(data["Science"].max()))
    output_lines.append("")
    output_lines.append("Full data:")
    output_lines.append(data.to_string(index=False))

    output_text = "\n".join(output_lines)

    file = open("output.txt", "w")
    file.write(output_text)
    file.close()

    print(output_text)

if __name__ == "__main__":
    main()