from datetime import datetime, timedelta
from typing import Optional, Dict, List, Set, Tuple, Any

def end_time_of_task(task) -> Optional[datetime]:
    """
    Berechnet die Endzeit einer Aufgabe basierend auf Startzeit und Dauer
    Gibt None zurück, wenn task oder time_slot None ist
    """
    try:
        if task is None or task.get_time_slot() is None:
            return None
        
        # Sicherere Variante mit timedelta statt hour replacement
        return task.get_time_slot().start_time + timedelta(hours=task.duration)
    except Exception:
        # Fehlerfall abfangen und None zurückgeben
        return None

def check_time_overlap(task1, task2) -> bool:
    """
    Prüft, ob zwei Aufgaben zeitlich überlappen
    Gibt False zurück, wenn einer der Parameter ungültig ist
    """
    try:
        # Prüfen ob alle nötigen Daten vorhanden sind
        if (task1 is None or task2 is None or 
            task1.get_time_slot() is None or task2.get_time_slot() is None):
            return False
        
        task1_start = task1.get_time_slot().start_time
        task1_end = task1_start + timedelta(hours=task1.duration)
        
        task2_start = task2.get_time_slot().start_time
        task2_end = task2_start + timedelta(hours=task2.duration)
        
        # Klassische Überlappungsformel
        return task1_start < task2_end and task2_start < task1_end
    except Exception:
        # Im Zweifelsfall keine Überlappung zurückgeben
        return False

def has_required_skills(employee, required_skills) -> bool:
    """
    Prüft, ob ein Mitarbeiter alle benötigten Fähigkeiten hat
    """
    try:
        if employee is None or required_skills is None:
            return False
        
        return all(employee.has_skill(skill) for skill in required_skills)
    except Exception:
        return False

def count_matching_skills(employee, required_skills) -> int:
    """
    Zählt die Anzahl der übereinstimmenden Fähigkeiten
    """
    try:
        if employee is None or required_skills is None:
            return 0
        
        return sum(1 for skill in required_skills if employee.has_skill(skill))
    except Exception:
        return 0

def is_within_working_hours(task) -> bool:
    """
    Prüft, ob eine Aufgabe innerhalb der Arbeitszeit (8-16 Uhr) beginnt
    """
    try:
        if task.get_time_slot() is None:
            return True  # Ignoriere nicht zugewiesene Aufgaben
        
        start_hour = task.get_time_slot().start_time.hour
        return 8 <= start_hour < 16
    except Exception:
        return False

def extends_beyond_working_hours(task) -> bool:
    """
    Prüft, ob eine Aufgabe über 16 Uhr hinausgeht
    """
    try:
        if task.get_time_slot() is None:
            return False  # Ignoriere nicht zugewiesene Aufgaben
        
        start_time = task.get_time_slot().start_time
        end_time = start_time + timedelta(hours=task.duration)
        
        # Aufgabe geht über 16 Uhr hinaus
        return end_time.hour >= 16 and end_time.minute > 0
    except Exception:
        return False

def is_consecutive_day(task1, task2) -> bool:
    """
    Prüft, ob zwei Aufgaben an aufeinanderfolgenden Tagen stattfinden
    """
    try:
        date1 = task1.get_time_slot().start_time.date()
        date2 = task2.get_time_slot().start_time.date()
        return abs((date2 - date1).days) == 1
    except Exception:
        return False

def has_minimum_rest(task1, task2, hours=11) -> bool:
    """
    Stellt sicher, dass eine Mindest-Ruhezeit zwischen Aufgaben liegt
    """
    try:
        # Endzeit der ersten Aufgabe
        end_time1 = task1.get_time_slot().start_time + timedelta(hours=task1.duration)
        # Startzeit der zweiten Aufgabe
        start_time2 = task2.get_time_slot().start_time
        
        # Berechne Stunden zwischen Ende von Task1 und Start von Task2
        if end_time1 < start_time2:
            rest_hours = (start_time2 - end_time1).total_seconds() / 3600
            return rest_hours >= hours
        else:
            rest_hours = (start_time2 - end_time1).total_seconds() / 3600
            return rest_hours >= hours
    except Exception:
        return False

def get_task_date(task) -> Optional[datetime.date]:
    """
    Gibt das Datum einer Aufgabe zurück
    """
    try:
        if task.get_time_slot() is None:
            return None
        return task.get_time_slot().start_time.date()
    except Exception:
        return None

def is_scheduled_after(prerequisite_task, dependent_task) -> bool:
    """
    Prüft, ob die abhängige Aufgabe nach der Voraussetzungs-Aufgabe geplant ist
    """
    try:
        prerequisite_end = prerequisite_task.get_time_slot().start_time + timedelta(hours=prerequisite_task.duration)
        dependent_start = dependent_task.get_time_slot().start_time
        return prerequisite_end <= dependent_start
    except Exception:
        return False

def employee_workload_variance(employee, hours, avg_hours) -> float:
    """
    Berechnet die Abweichung der Arbeitsbelastung eines Mitarbeiters vom Durchschnitt
    """
    try:
        return abs(hours - avg_hours)
    except Exception:
        return 0

def priority_score(task) -> int:
    """
    Berechnet den Prioritätswert einer Aufgabe
    """
    try:
        if hasattr(task, 'priority'):
            if task.priority == 'high':
                return 3
            elif task.priority == 'medium':
                return 2
            else:
                return 1
        return 0
    except Exception:
        return 0

def are_same_day(task1, task2) -> bool:
    """
    Prüft, ob zwei Aufgaben am selben Tag sind
    """
    try:
        date1 = task1.get_time_slot().start_time.date()
        date2 = task2.get_time_slot().start_time.date()
        return date1 == date2
    except Exception:
        return False

def are_contiguous(task1, task2) -> bool:
    """
    Prüft, ob zwei Aufgaben aufeinanderfolgend sind (keine Zeitlücke dazwischen)
    """
    try:
        end_time1 = task1.get_time_slot().start_time + timedelta(hours=task1.duration)
        start_time2 = task2.get_time_slot().start_time
        
        # Kleine Puffer erlauben (z.B. 15 Minuten)
        buffer = timedelta(minutes=15)
        return abs(end_time1 - start_time2) <= buffer
    except Exception:
        return False

def calculate_gap(task1, task2) -> float:
    """
    Berechnet die Lücke zwischen zwei Aufgaben in Stunden
    """
    try:
        end_time1 = task1.get_time_slot().start_time + timedelta(hours=task1.duration)
        start_time2 = task2.get_time_slot().start_time
        
        # Absolute Lücke in Stunden zurückgeben
        return abs((end_time1 - start_time2).total_seconds() / 3600)
    except Exception:
        return 0

def is_during_vacation(employee, time) -> bool:
    """
    Prüft, ob ein Zeitpunkt während des Urlaubs eines Mitarbeiters liegt
    """
    try:
        if hasattr(employee, 'vacations'):
            for start_date, end_date in employee.vacations:
                if start_date <= time.date() <= end_date:
                    return True
        return False
    except Exception:
        return False

def requires_break(employee, task) -> bool:
    """
    Prüft, ob eine Aufgabe eine Pause erfordert (länger als 6 Stunden)
    """
    try:
        # Wenn die Aufgabe länger als 6 Stunden ist, wird eine Pause benötigt
        return task.duration > 6
    except Exception:
        return False

def get_tasks_for_employee_on_day(employee, day, all_tasks) -> List:
    """
    Gibt alle Aufgaben eines Mitarbeiters an einem bestimmten Tag zurück
    """
    try:
        tasks_for_employee = []
        
        for task in all_tasks:
            if (task.get_assigned_employee() == employee and
                task.get_time_slot() is not None and
                task.get_time_slot().start_time.date() == day):
                tasks_for_employee.append(task)
        
        return sorted(tasks_for_employee, key=lambda t: t.get_time_slot().start_time)
    except Exception:
        return []

def has_break_scheduled(employee, task) -> bool:
    """
    Prüft, ob eine ausreichende Pause (mind. 30 Minuten) eingeplant ist
    
    Diese Funktion ist komplexer und müsste weiter implementiert werden,
    um alle angrenzenden Aufgaben eines Tages zu berücksichtigen.
    
    Vorläufige vereinfachte Implementation:
    - Prüft, ob der Task selbst eine Pause hat (wenn die Aufgabe länger als 6 Stunden ist)
    """
    try:
        # Wenn eine Aufgabe länger als 6 Stunden ist, sollten wir eigentlich
        # prüfen, ob innerhalb oder nach der Aufgabe eine Pause geplant ist.
        # Da Aufgaben aktuell keine internen Pausen haben und wir den vollen Aufgabenplan
        # nicht kennen, ist diese Implementierung vereinfacht.
        
        # Für eine richtige Implementierung müssten wir alle Aufgaben des Mitarbeiters an diesem Tag
        # kennen und die Lücken zwischen ihnen analysieren.
        
        # Vereinfachte Version: Aufgaben über 6 Stunden benötigen generell eine Pause
        # Hier wird angenommen, dass wenn der Task selbst eine Pause erfordert,
        # diese nicht eingeplant ist (deshalb False).
        return False
    except Exception:
        return False

def find_continuous_work_blocks(employee, day, all_tasks) -> List[Tuple[datetime, datetime]]:
    """
    Findet Blöcke kontinuierlicher Arbeit für einen Mitarbeiter an einem Tag
    
    Diese Funktion könnte für eine vollständige Implementierung der has_break_scheduled-Funktion
    verwendet werden, um zusammenhängende Arbeitsblöcke zu finden und zu prüfen, ob diese
    länger als 6 Stunden sind und ob eine Pause eingeplant ist.
    """
    try:
        # Aufgaben des Mitarbeiters an diesem Tag holen und nach Startzeit sortieren
        tasks = get_tasks_for_employee_on_day(employee, day, all_tasks)
        if not tasks:
            return []
        
        # Kontinuierliche Arbeitsblöcke identifizieren
        blocks = []
        current_block_start = tasks[0].get_time_slot().start_time
        current_block_end = current_block_start + timedelta(hours=tasks[0].duration)
        
        for i in range(1, len(tasks)):
            task = tasks[i]
            task_start = task.get_time_slot().start_time
            task_end = task_start + timedelta(hours=task.duration)
            
            # Wenn der Abstand zum vorherigen Block kleiner als 30 Minuten (0.5h) ist,
            # betrachten wir es als zusammenhängenden Block
            if (task_start - current_block_end).total_seconds() / 3600 < 0.5:
                # Block erweitern
                current_block_end = task_end
            else:
                # Neuen Block starten
                blocks.append((current_block_start, current_block_end))
                current_block_start = task_start
                current_block_end = task_end
        
        # Letzten Block hinzufügen
        blocks.append((current_block_start, current_block_end))
        
        return blocks
    except Exception:
        return []






def is_preferred_working_time(employee, time_slot):
    """
    Überprüft, ob ein Zeitslot in den bevorzugten Arbeitszeiten eines Mitarbeiters liegt.
    Gibt 1 zurück, wenn ja, sonst 0.
    """
    try:
        if not hasattr(employee, 'working_hours') or not employee.working_hours:
            return 0
        
        # Wochentag des Zeitslots ermitteln (0=Montag, 6=Sonntag)
        day_of_week = time_slot.start_time.weekday()
        
        # Bevorzugte Arbeitszeiten für diesen Tag prüfen
        day_prefs = employee.working_hours.get(day_of_week)
        if not day_prefs or not day_prefs.get("preferred", False):
            return 0
        
        # Start- und Endzeit aus den Präferenzen
        pref_start = day_prefs.get("start", "08:00")
        pref_end = day_prefs.get("end", "17:00")
        
        # Konvertieren der Strings in datetime.time-Objekte
        pref_start_time = datetime.strptime(pref_start, "%H:%M").time()
        pref_end_time = datetime.strptime(pref_end, "%H:%M").time()
        
        # Startzeit des Zeitslots
        slot_time = time_slot.start_time.time()
        
        # Prüfen, ob die Startzeit innerhalb des bevorzugten Zeitrahmens liegt
        if pref_start_time <= slot_time < pref_end_time:
            return 1
        
        return 0
    except Exception as e:
        print(f"Fehler bei der Prüfung bevorzugter Arbeitszeiten: {str(e)}")
        return 0