// دفتر نمره و کارنامه - سی‌پلاس‌پلاس
// کد ساده و جمع‌وجور :)

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

struct Student {
    string name;
    vector<pair<string, double>> grades; // درس و نمره
};

vector<Student> students;

// معدل یه نفر
double average(Student s) {
    if (s.grades.empty()) return 0;
    double sum = 0;
    for (auto g : s.grades) sum += g.second;
    return sum / s.grades.size();
}

// ذخیره توی فایل
void save() {
    ofstream file("data.txt");
    for (auto s : students) {
        file << s.name << "\n" << s.grades.size() << "\n";
        for (auto g : s.grades)
            file << g.first << "|" << g.second << "\n";
    }
}

// خوندن از فایل
void load() {
    ifstream file("data.txt");
    string name;
    while (getline(file, name)) {
        if (name.empty()) continue;
        Student s;
        s.name = name;
        int count;
        file >> count;
        file.ignore();
        for (int i = 0; i < count; i++) {
            string line;
            getline(file, line);
            int pos = line.find('|');
            s.grades.push_back({line.substr(0, pos),
                                stod(line.substr(pos + 1))});
        }
        students.push_back(s);
    }
}

// پیدا کردن با اسم، اگه نبود -1
int find(string name) {
    for (int i = 0; i < students.size(); i++)
        if (students[i].name == name) return i;
    return -1;
}

int main() {
#ifdef _WIN32
    system("chcp 65001 > nul"); // فارسی درست دیده بشه
#endif
    load();
    cout << "سلام! دفتر نمره :)\n";

    while (true) {
        cout << "\n1) دانش‌آموز جدید\n2) ثبت نمره\n3) کارنامه\n";
        cout << "4) رتبه‌بندی\n0) خروج\nانتخابت: ";
        int choice;
        if (!(cin >> choice)) break;
        cin.ignore();
        if (choice == 0) break;

        if (choice == 1) {
            cout << "اسم: ";
            string name;
            getline(cin, name);
            if (find(name) != -1) cout << "قبلاً هست!\n";
            else {
                students.push_back({name, {}});
                save();
                cout << "اضافه شد :)\n";
            }
        }
        else if (choice == 2) {
            cout << "اسم دانش‌آموز: ";
            string name;
            getline(cin, name);
            int i = find(name);
            if (i == -1) {
                cout << "پیداش نکردم!\n";
                continue;
            }
            cout << "درس: ";
            string subject;
            getline(cin, subject);
            cout << "نمره: ";
            double score;
            cin >> score;
            cin.ignore();
            if (score < 0 || score > 20) {
                cout << "نمره باید ۰ تا ۲۰ باشه!\n";
                continue;
            }
            students[i].grades.push_back({subject, score});
            save();
            cout << "ثبت شد. معدلش: " << average(students[i]) << "\n";
        }
        else if (choice == 3) {
            cout << "اسم دانش‌آموز: ";
            string name;
            getline(cin, name);
            int i = find(name);
            if (i == -1) {
                cout << "پیداش نکردم!\n";
                continue;
            }
            cout << "\nکارنامه " << name << "\n";
            for (auto g : students[i].grades)
                cout << g.first << " : " << g.second << "\n";
            cout << "معدل: " << average(students[i]) << "\n";
        }
        else if (choice == 4) {
            sort(students.begin(), students.end(),
                 [](Student a, Student b) {
                     return average(a) > average(b);
                 });
            cout << "\nرتبه‌بندی کلاس:\n";
            for (int i = 0; i < students.size(); i++)
                cout << i + 1 << ". " << students[i].name
                     << " - معدل " << average(students[i]) << "\n";
        }
    }
    cout << "خداحافظ!\n";
    return 0;
}
