# 🧠 Olympiad Participants Formatter

This program processes a list of participants who qualified for a Computer Olympiad, standardizes their names, sorts them by gender and alphabetically, and prints the formatted list.

---

## 📌 Problem Description

Participants' data is given in the format:

gender.name.language


- `gender`: `m` for male or `f` for female  
- `name`: may be written in mixed uppercase/lowercase letters  
- `language`: the programming language used in the contest

The program must:
1. Standardize the name (first letter uppercase, the rest lowercase)
2. Print female participants first, then male participants
3. Sort names alphabetically within each gender group
4. Print the result in the following format:

gender Name Language


---

## 🧪 Example

### Input
4
m.hosSein.python
f.miNa.C
m.aHMad.C++
f.Sara.java


### Output
f Mina C
f Sara java
m Ahmad C++
m Hossein python