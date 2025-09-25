  #include <iostream>
#include <cstring>
#include <string>
using namespace std;

// Table классы
class Table {
public:
    char property_ID[10];
    char str_color[10];
    float f_price;
    int i_year_made;
    string str_material;

    // Әдепкі конструктор
    Table() {
        property_ID[0] = '\0';
        str_color[0] = '\0';
        f_price = 0.0;
        i_year_made = 0;
        str_material = "";
    }

    // Параметрлі конструктор
    Table(const char* id, const char* color, float price, int year, string material) {
        strncpy(property_ID, id, sizeof(property_ID) - 1);
        property_ID[sizeof(property_ID) - 1] = '\0';
        strncpy(str_color, color, sizeof(str_color) - 1);
        str_color[sizeof(str_color) - 1] = '\0';
        f_price = price;
        i_year_made = year;
        str_material = material;
    }

    // Мәліметтерді шығару функциясы
    void print() {
        cout << property_ID << "  " << str_color << "  " << f_price << "  " << str_material << endl;
    }
};

// Student классы
class Student {
public:
    string student_ID;
    string name;
    int age;
    float weight;
    float GPA;

    Student() : age(0), weight(0.0), GPA(0.0) {}

    Student(string id, string n, int a, float w, float gpa) 
        : student_ID(id), name(n), age(a), weight(w), GPA(gpa) {}
};

// Class классы
class Class {
public:
    int room_number;
    int available_seat;
    bool has_Projector;
    int amount_of_computer;
    bool is_lecture;

    Class() : room_number(0), available_seat(0), has_Projector(false), amount_of_computer(0), is_lecture(false) {}

    Class(int room, int seats, bool projector, int computers, bool lecture) 
        : room_number(room), available_seat(seats), has_Projector(projector), amount_of_computer(computers), is_lecture(lecture) {}
};

// Subject классы
class Subject {
public:
    string name;
    int code;
    int credit;
    string instructor_name;

    Subject() : code(0), credit(0) {}

    Subject(string n, int c, int cr, string instructor) 
        : name(n), code(c), credit(cr), instructor_name(instructor) {}
};

int main() {
    // Table объектілерін жасау
    Table tables[4];
    tables[0] = Table("AB00123", "white", 15000.50, 2024, "metal");
    tables[1] = Table("AB00124", "red", 14000.50, 2024, "wood");
    tables[2] = Table("AB00125", "black", 12000.50, 2024, "wood");
    tables[3] = Table("AB00126", "black", 12000.50, 2024, "wood");

    // Table мәліметтерін шығару
    cout << "Table ID  Color  Price  Material" << endl;
    for (int i = 0; i < 4; i++) {
        tables[i].print();
    }

    // Студент объектісін жасау
    Student student("S001", "Ali", 20, 75.5, 3.5);
    cout << "Student ID: " << student.student_ID << ", Name: " << student.name << ", Age: " << student.age 
         << ", Weight: " << student.weight << ", GPA: " << student.GPA << endl;

    // Class объектісін жасау
    Class classroom(101, 30, true, 10, true);
    cout << "Room Number: " << classroom.room_number << ", Available Seats: " << classroom.available_seat 
         << ", Has Projector: " << (classroom.has_Projector ? "Yes" : "No") 
         << ", Amount of Computers: " << classroom.amount_of_computer 
         << ", Is Lecture Room: " << (classroom.is_lecture ? "Yes" : "No") << endl;

    // Subject объектісін жасау
    Subject subject("Mathematics", 101, 3, "Dr. Smith");
    cout << "Subject Name: " << subject.name << ", Code: " << subject.code 
         << ", Credit: " << subject.credit << ", Instructor: " << subject.instructor_name << endl;

    return 0;
}