// دفتر نمره و کارنامه - نسخه سی‌پلاس‌پلاس
// یه برنامه ساده و جمع‌وجور برای ثبت نمره دانش‌آموزا

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <algorithm>
#include <iomanip>

using namespace std;

// هر نمره: اسم درس + نمره
struct Grade {
    string subject;
    double score;
};

// هر دانش‌آموز: اسم + لیست نمره‌هاش
struct Student {
    string name;
    vector<Grade> grades;
};

vector<Student> students;
const string FILE_NAME = "data.txt";

// معدل یه دانش‌آموز
double averageOf(const Student& s) {
    if (s.grades.empty()) return 0;
    double sum = 0;
    for (auto& g : s.grades) sum += g.score;
    return sum / s.grades.size();
}

// ذخیره توی فایل
void saveData() {
    ofstream file(FILE_NAME);
    for (auto& s : students) {
        file << s.name << "\n";
        file << s.grades.size() << "\n";
        for (auto& g : s.grades)
            file << g.subject << "|" << g.score << "\n";
    }
}

// خوندن از فایل
void loadData() {
    ifstream file(FILE_NAME);
    if (!file) return; // فایل نیست؟ اشکالی نداره
    string name;
    while (getline(file, name)) {
        if (name.empty()) continue;
        Student s;
        s.name = name;
        int count = 0;
        file >> count;
        file.ignore();
        for (int i = 0; i < count; i++) {
            string line;
            getline(file, line);
            size_t pos = line.find('|');
            if (pos == string::npos) continue;
            Grade g;
            g.subject = line.substr(0, pos);
            g.score = stod(line.substr(pos + 1));
            s.grades.push_back(g);
        }
        students.push_back(s);
    }
}

// پیدا کردن دانش‌آموز با اسم
int findStudent(const string& name) {
    for (int i = 0; i < (int)students.size(); i++)
        if (students[i].name == name) return i;
    return -1;
}

void addStudent() {
    cout << "اسم دانش‌آموز: ";
    string name;
    getline(cin, name);
    if (name.empty()) return;
    if (findStudent(name) != -1) {
        cout << "این دانش‌آموز قبلاً هست!\n";
        return;
    }
    students.push_back({name, {}});
    saveData();
    cout << "اضافه شد :)\n";
}

void addGrade() {
    cout << "اسم دانش‌آموز: ";
    string name;
    getline(cin, name);
    int i = findStudent(name);
    if (i == -1) {
        cout << "پیداش نکردم. اول اضافه‌ش کن.\n";
        return;
    }
    cout << "اسم درس: ";
    string subject;
    getline(cin, subject);
    cout << "نمره (۰ تا ۲۰): ";
    double score;
    cin >> score;
    cin.ignore();
    if (score < 0 || score > 20) {
        cout << "نمره باید بین ۰ تا ۲۰ باشه!\n";
        return;
    }
    students[i].grades.push_back({subject, score});
    saveData();
    cout << "نمره ثبت شد. معدلش الان: "
         << fixed << setprecision(2) << averageOf(students[i]) << "\n";
}

// کارنامه یه نفر
void reportCard() {
    cout << "اسم دانش‌آموز: ";
    string name;
    getline(cin, name);
    int i = findStudent(name);
    if (i == -1) {
        cout << "پیداش نکردم.\n";
        return;
    }
    cout << "\n===== کارنامه " << students[i].name << " =====\n";
    for (auto& g : students[i].grades)
        cout << g.subject << " : " << g.score << "\n";
    cout << "--------------------------\n";
    cout << "معدل: " << fixed << setprecision(2)
         << averageOf(students[i]) << "\n\n";
}

// رتبه‌بندی کلاس
void ranking() {
    if (students.empty()) {
        cout << "هنوز دانش‌آموزی نیست.\n";
        return;
    }
    vector<Student> sorted = students;
    sort(sorted.begin(), sorted.end(),
         [](const Student& a, const Student& b) {
             return averageOf(a) > averageOf(b);
         });
    cout << "\n===== رتبه‌بندی کلاس =====\n";
    for (int i = 0; i < (int)sorted.size(); i++)
        cout << (i + 1) << ". " << sorted[i].name << " - معدل: "
             << fixed << setprecision(2) << averageOf(sorted[i]) << "\n";
    cout << "\n";
}

void listStudents() {
    if (students.empty()) {
        cout << "هنوز دانش‌آموزی نیست.\n";
        return;
    }
    cout << "\n===== دانش‌آموزا =====\n";
    for (auto& s : students)
        cout << "- " << s.name << " (" << s.grades.size() << " نمره)\n";
    cout << "\n";
}

int main() {
#ifdef _WIN32
    system("chcp 65001 > nul"); // برای درست دیده شدن فارسی توی ویندوز
#endif
    loadData();
    cout << "سلام! به دفتر نمره خوش اومدی :)\n";

    while (true) {
        cout << "\n1) اضافه کردن دانش‌آموز\n";
        cout << "2) ثبت نمره\n";
        cout << "3) کارنامه\n";
        cout << "4) رتبه‌بندی کلاس\n";
        cout << "5) لیست دانش‌آموزا\n";
        cout << "0) خروج\n";
        cout << "انتخابت: ";

        int choice;
        if (!(cin >> choice)) break;
        cin.ignore();

        if (choice == 0) break;
        else if (choice == 1) addStudent();
        else if (choice == 2) addGrade();
        else if (choice == 3) reportCard();
        else if (choice == 4) ranking();
        else if (choice == 5) listStudents();
        else cout << "این گزینه نیست!\n";
    }

    cout << "خداحافظ!\n";
    return 0;
}
