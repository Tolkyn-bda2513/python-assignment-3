import os
import csv
import json
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

FILENAME = 'global_university_students_performance_habits_10000.csv'


class FileManager:
    def __init__(self, filename):
        self.filename = filename
    
    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        return False

    def create_output_folder(self):
        if not os.path.exists('output'):
            os.makedirs('output')
            print("Folder 'output' created.")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                self.students = list(csv.DictReader(f))
            print(f"Loaded {len(self.students)} rows.")
            return self.students
        except Exception as e:
            print(f"Error loading data: {e}")
            return []

    def preview(self):
        print("\nPreview (First 5 rows):")
        for s in self.students[:5]:
            print(f"{s['student_id']} | GPA: {s['GPA']} | Score: {s['final_exam_score']}")

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("\nAnalyzing (Variant D)...")
        
        sorted_data = sorted(
            self.students, 
            key=lambda x: float(x['final_exam_score']), 
            reverse=True
        )
        self.result['top_10'] = sorted_data[:10]
        
        high_gpa = list(filter(lambda x: float(x['GPA']) >= 3.9, self.students))
        self.result['high_gpa_count'] = len(high_gpa)

    def print_results(self):
        print("Top 10 Students:")
        for i, s in enumerate(self.result['top_10'], 1):
            print(f"{i}. {s['student_id']} - Score: {s['final_exam_score']}")

class ResultSaver:
    def __init__(self, data):
        self.data = data

    def save(self):
        try:
            with open('output/result.json', 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
            print("\nSuccess! Result saved to output/result.json")
        except Exception as e:
            print(f"Save error: {e}")

if __name__ == "__main__":
    fm = FileManager(FILENAME)
    if fm.check_file():
        fm.create_output_folder()
        
        dl = DataLoader(FILENAME)
        if dl.load():
            dl.preview()
            
            analyser = DataAnalyser(dl.students)
            analyser.analyse()
            analyser.print_results()
            
            saver = ResultSaver(analyser.result)
            saver.save()
