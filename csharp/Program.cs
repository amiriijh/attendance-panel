// پنل حاضر غایب - نسخه سی‌شارپ
// برنامه ویندوزی ساده برای حضور و غیاب کلاس
// با Visual Studio یه پروژه Windows Forms بساز و این فایل رو جای Program.cs بذار

using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Windows.Forms;

namespace AttendancePanel
{
    class MainForm : Form
    {
        // رنگا: مشکی، سبز، آبی لجنی
        static readonly Color Bg = Color.FromArgb(10, 15, 13);
        static readonly Color Card = Color.FromArgb(18, 33, 26);
        static readonly Color Green = Color.FromArgb(31, 174, 107);
        static readonly Color Blue = Color.FromArgb(61, 107, 122);

        List<string> students = new List<string>();
        Dictionary<string, string> todayStatus = new Dictionary<string, string>();
        FlowLayoutPanel listPanel;
        TextBox nameBox;
        Label statsLabel;
        string today = DateTime.Now.ToString("yyyy-MM-dd");
        const string FileName = "data.txt";

        public MainForm()
        {
            Text = "پنل حاضر غایب";
            Width = 580;
            Height = 640;
            BackColor = Bg;
            RightToLeft = RightToLeft.Yes;

            var title = new Label
            {
                Text = "پنل حاضر غایب",
                Font = new Font("Tahoma", 20, FontStyle.Bold),
                ForeColor = Green,
                AutoSize = true,
                Location = new Point(200, 15)
            };
            Controls.Add(title);

            nameBox = new TextBox
            {
                Font = new Font("Tahoma", 12),
                Width = 220,
                Location = new Point(300, 70)
            };
            Controls.Add(nameBox);

            var addButton = new Button
            {
                Text = "اضافه کن",
                Font = new Font("Tahoma", 11, FontStyle.Bold),
                BackColor = Green,
                ForeColor = Color.White,
                Width = 90,
                Height = 32,
                Location = new Point(200, 68)
            };
            addButton.Click += (s, e) => AddStudent();
            Controls.Add(addButton);

            statsLabel = new Label
            {
                Font = new Font("Tahoma", 11),
                ForeColor = Color.White,
                AutoSize = true,
                Location = new Point(200, 115)
            };
            Controls.Add(statsLabel);

            listPanel = new FlowLayoutPanel
            {
                Location = new Point(10, 150),
                Width = 545,
                Height = 440,
                AutoScroll = true,
                BackColor = Bg
            };
            Controls.Add(listPanel);

            LoadData();
            RefreshList();
        }

        void AddStudent()
        {
            string name = nameBox.Text.Trim();
            if (name == "") return;
            if (students.Contains(name))
            {
                MessageBox.Show("این دانش‌آموز قبلاً هست!");
                return;
            }
            students.Add(name);
            nameBox.Clear();
            SaveData();
            RefreshList();
        }

        void SetStatus(string name, string status)
        {
            todayStatus[name] = status;
            SaveData();
            RefreshList();
        }

        void RefreshList()
        {
            listPanel.Controls.Clear();
            int present = 0, absent = 0;
            foreach (var name in students)
            {
                string status = todayStatus.ContainsKey(name)
                    ? todayStatus[name] : "-";
                if (status == "حاضر") present++;
                if (status == "غایب") absent++;

                var row = new Panel { Width = 520, Height = 46, BackColor = Card };
                var label = new Label
                {
                    Text = name + "   (" + status + ")",
                    Font = new Font("Tahoma", 12),
                    ForeColor = Color.White,
                    AutoSize = true,
                    Location = new Point(360, 12)
                };
                row.Controls.Add(label);

                string[] options = { "حاضر", "غایب", "تأخیر", "موجه" };
                for (int i = 0; i < options.Length; i++)
                {
                    string option = options[i];
                    string studentName = name;
                    var button = new Button
                    {
                        Text = option,
                        Font = new Font("Tahoma", 10),
                        BackColor = Blue,
                        ForeColor = Color.White,
                        Width = 70,
                        Height = 32,
                        Location = new Point(10 + i * 76, 7)
                    };
                    button.Click += (s, e) => SetStatus(studentName, option);
                    row.Controls.Add(button);
                }
                listPanel.Controls.Add(row);
            }
            statsLabel.Text = "امروز: " + present + " حاضر، " + absent +
                              " غایب، " + students.Count + " نفر کل";
        }

        void SaveData()
        {
            var lines = new List<string>();
            lines.AddRange(students);
            lines.Add("---");
            foreach (var pair in todayStatus)
                lines.Add(today + "|" + pair.Key + "|" + pair.Value);
            File.WriteAllLines(FileName, lines);
        }

        void LoadData()
        {
            if (!File.Exists(FileName)) return;
            bool afterSeparator = false;
            foreach (var line in File.ReadAllLines(FileName))
            {
                if (line == "---") { afterSeparator = true; continue; }
                if (!afterSeparator)
                {
                    if (line.Trim() != "") students.Add(line);
                }
                else
                {
                    var parts = line.Split('|');
                    if (parts.Length == 3 && parts[0] == today)
                        todayStatus[parts[1]] = parts[2];
                }
            }
        }
    }

    static class Program
    {
        [STAThread]
        static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new MainForm());
        }
    }
}
