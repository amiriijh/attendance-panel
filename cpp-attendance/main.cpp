// پنل حاضر غایب - نسخه سی‌پلاس‌پلاس
// برنامه ساده حضور و غیاب کلاس

#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <map>
#include <ctime>

using namespace std;

vector<string> students;
// وضعیت هر نفر برای هر روز: records[تاریخ][اسم] = حاضر/غایب/تأخیر/موجه
map<string, map<string, string>> records;
const string FILE_NAME = "data.txt";

// تاریخ امروز به شکل 2026-12-29
string today() {
    time_t now = time(nullptr);
    char buf[11];
    strftime(buf, sizeof(buf), "%Y-%m-%d", localtime(&now));
    return string(buf);
}

void saveData() {
    ofstream file(FILE_NAME);
    file << students.size() << "\n";
    for (auto& s : students) file << s << "\n";
    for (auto& day : records)
        for (auto& p : day.second)
            file << day.first << "|" << p.first << "|" << p.second << "\n";
}

void loadData() {
    ifstream file(FILE_NAME);
    if (!file) return;
    int count = 0;
    file >> count;
    file.ignore();
    for (int i = 0; i < count; i++) {
        string name;
        getline(file, name);
        if (!name.empty()) students.push_back(name);
    }
    string line;
    while (getline(file, line)) {
        size_t a = line.find('|');
        size_t b = line.find('|', a + 1);
        if (a == string::npos || b == string::npos) continue;
        records[line.substr(0, a)][line.substr(a + 1, b - a - 1)] =
            line.substr(b + 1);
    }
}

bool exists(const string& name) {
    for (auto& s : students)
        if (s == name) return true;
    return false;
}

void addStudent() {
    cout << "اسم دانش‌آموز: ";
    string name;
    getline(cin, name);
    if (name.empty()) return;
    if (exists(name)) {
        cout << "این دانش‌آموز قبلاً هست!\n";
        return;
    }
    students.push_back(name);
    saveData();
    cout << "اضافه شد :)\n";
}

// ثبت وضعیت همه برای امروز، یکی‌یکی
void takeAttendance() {
    if (students.empty()) {
        cout << "هنوز دانش‌آموزی نیست.\n";
        return;
    }
    cout << "برای هر نفر عدد بزن: 1 حاضر، 2 غایب، 3 تأخیر، 4 موجه\n";
    for (auto& name : students) {
        cout << name << " : ";
        int choice;
        cin >> choice;
        string status = "حاضر";
        if (choice == 2) status = "غایب";
        else if (choice == 3) status = "تأخیر";
        else if (choice == 4) status = "موجه";
        records[today()][name] = status;
    }
    cin.ignore();
    saveData();
    cout << "ثبت شد!\n";
}

void todayReport() {
    auto& rec = records[today()];
    int present = 0, absent = 0;
    cout << "\n===== گزارش امروز (" << today() << ") =====\n";
    for (auto& name : students) {
        string status = rec.count(name) ? rec[name] : "ثبت نشده";
        cout << name << " : " << status << "\n";
        if (status == "حاضر") present++;
        if (status == "غایب") absent++;
    }
    cout << "حاضر: " << present << " ، غایب: " << absent << "\n\n";
}

// درصد حضور هر نفر توی همه روزا
void attendancePercent() {
    cout << "\n===== درصد حضور =====\n";
    for (auto& name : students) {
        int total = 0, present = 0;
        for (auto& day : records) {
            if (day.second.count(name)) {
                total++;
                if (day.second[name] == "حاضر") present++;
            }
        }
        double percent = total ? (100.0 * present / total) : 0;
        cout << name << " : " << percent << "%"
             << " (" << present << " از " << total << " روز)\n";
    }
    cout << "\n";
}

int main() {
#ifdef _WIN32
    system("chcp 65001 > nul"); // فارسی توی ویندوز درست دیده بشه
#endif
    loadData();
    cout << "سلام! پنل حاضر غایب :)\n";

    while (true) {
        cout << "\n1) اضافه کردن دانش‌آموز\n";
        cout << "2) حضور و غیاب امروز\n";
        cout << "3) گزارش امروز\n";
        cout << "4) درصد حضور\n";
        cout << "0) خروج\n";
        cout << "انتخابت: ";

        int choice;
        if (!(cin >> choice)) break;
        cin.ignore();

        if (choice == 0) break;
        else if (choice == 1) addStudent();
        else if (choice == 2) takeAttendance();
        else if (choice == 3) todayReport();
        else if (choice == 4) attendancePercent();
        else cout << "این گزینه نیست!\n";
    }

    cout << "خداحافظ!\n";
    return 0;
}
