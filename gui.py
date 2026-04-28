"""
Графический интерфейс для Weather Diary
Автор: Мирсаитов Ильдар Ренатович
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from weather_manager import WeatherManager

class WeatherDiaryGUI:
    """Основной класс GUI приложения"""
    
    def __init__(self, root):
        self.root = root
        self.weather_manager = WeatherManager()
        
        # Настройка главного окна
        self.root.title("Weather Diary - Дневник погоды")
        self.root.geometry("1000x700")
        self.root.configure(bg='#1a1a2e')
        
        # Создание интерфейса
        self.create_widgets()
        
        # Загрузка данных
        self.refresh_records_list()
        self.update_date_filter()
        self.update_statistics()
    
    def create_widgets(self):
        """Создание всех виджетов интерфейса"""
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Заголовок
        title_label = tk.Label(main_frame, text="🌤️ Дневник погоды 🌧️", 
                               font=('Arial', 20, 'bold'), bg='#1a1a2e', fg='#e94560')
        title_label.pack(pady=10)
        
        # Форма добавления
        self.create_input_frame(main_frame)
        
        # Панель фильтрации
        self.create_filter_frame(main_frame)
        
        # Статистика
        self.create_stats_frame(main_frame)
        
        # Таблица
        self.create_records_table(main_frame)
        
        # Статус бар
        self.status_var = tk.StringVar()
        self.status_var.set("✅ Готов к работе")
        status_bar = tk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W, bg='#16213e', fg='#cbd5e1')
        status_bar.pack(fill=tk.X, pady=(10, 0))
    
    def create_input_frame(self, parent):
        """Создание формы ввода новой записи"""
        input_frame = tk.LabelFrame(parent, text="➕ Добавить запись о погоде", 
                                     font=('Arial', 11, 'bold'), bg='#1a1a2e', fg='white',
                                     bd=2, relief=tk.GROOVE)
        input_frame.pack(fill=tk.X, pady=10)
        
        inner_frame = tk.Frame(input_frame, bg='#1a1a2e')
        inner_frame.pack(padx=15, pady=15)
        
        # Дата
        tk.Label(inner_frame, text="📅 Дата (ГГГГ-ММ-ДД):", bg='#1a1a2e', fg='white',
                font=('Arial', 10)).grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.date_entry = tk.Entry(inner_frame, width=15, font=('Arial', 11),
                                    bg='#16213e', fg='white', insertbackground='white')
        self.date_entry.grid(row=0, column=1, padx=5, pady=5)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Температура
        tk.Label(inner_frame, text="🌡️ Температура (°C):", bg='#1a1a2e', fg='white',
                font=('Arial', 10)).grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        self.temp_entry = tk.Entry(inner_frame, width=10, font=('Arial', 11),
                                    bg='#16213e', fg='white', insertbackground='white')
        self.temp_entry.grid(row=0, column=3, padx=5, pady=5)
        
        # Осадки
        tk.Label(inner_frame, text="☔ Осадки:", bg='#1a1a2e', fg='white',
                font=('Arial', 10)).grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.precipitation_var = tk.BooleanVar(value=False)
        self.precipitation_check = tk.Checkbutton(inner_frame, variable=self.precipitation_var, 
                                                   bg='#1a1a2e', fg='white', selectcolor='#1a1a2e')
        self.precipitation_check.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
        
        # Описание
        tk.Label(inner_frame, text="📝 Описание погоды:", bg='#1a1a2e', fg='white',
                font=('Arial', 10)).grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.desc_entry = tk.Entry(inner_frame, width=40, font=('Arial', 11),
                                    bg='#16213e', fg='white', insertbackground='white')
        self.desc_entry.grid(row=1, column=3, padx=5, pady=5)
        
        # Кнопка добавления
        add_btn = tk.Button(inner_frame, text="➕ Добавить запись", 
                           command=self.add_record, bg='#e94560', fg='white',
                           font=('Arial', 11, 'bold'), padx=20, pady=5)
        add_btn.grid(row=2, column=0, columnspan=4, pady=10)
    
    def create_filter_frame(self, parent):
        """Создание панели фильтрации"""
        filter_frame = tk.LabelFrame(parent, text="🔍 Фильтрация записей", 
                                      font=('Arial', 11, 'bold'), bg='#1a1a2e', fg='white',
                                      bd=2, relief=tk.GROOVE)
        filter_frame.pack(fill=tk.X, pady=10)
        
        inner_frame = tk.Frame(filter_frame, bg='#1a1a2e')
        inner_frame.pack(padx=15, pady=10)
        
        # Фильтр по дате
        tk.Label(inner_frame, text="📅 По дате:", bg='#1a1a2e', fg='white').grid(row=0, column=0, padx=5)
        self.date_filter_var = tk.StringVar(value="Все даты")
        self.date_filter_combo = ttk.Combobox(inner_frame, textvariable=self.date_filter_var, 
                                               width=15, state='readonly')
        self.date_filter_combo.grid(row=0, column=1, padx=5)
        self.date_filter_combo.bind('<<ComboboxSelected>>', lambda e: self.apply_filters())
        
        # Фильтр по температуре
        tk.Label(inner_frame, text="🌡️ Температура выше (°C):", bg='#1a1a2e', fg='white').grid(row=0, column=2, padx=5)
        self.temp_filter_var = tk.StringVar(value="")
        self.temp_filter_entry = tk.Entry(inner_frame, textvariable=self.temp_filter_var, width=8,
                                           bg='#16213e', fg='white', insertbackground='white')
        self.temp_filter_entry.grid(row=0, column=3, padx=5)
        
        # Кнопки
        btn_frame = tk.Frame(inner_frame, bg='#1a1a2e')
        btn_frame.grid(row=1, column=0, columnspan=4, pady=10)
        
        apply_btn = tk.Button(btn_frame, text="🔍 Применить фильтры", 
                             command=self.apply_filters, bg='#533483', fg='white', padx=15)
        apply_btn.pack(side=tk.LEFT, padx=5)
        
        reset_btn = tk.Button(btn_frame, text="🔄 Сбросить фильтры", 
                             command=self.reset_filters, bg='#e94560', fg='white', padx=15)
        reset_btn.pack(side=tk.LEFT, padx=5)
    
    def create_stats_frame(self, parent):
        """Создание панели статистики"""
        self.stats_frame = tk.LabelFrame(parent, text="📊 Статистика", 
                                          font=('Arial', 11, 'bold'), bg='#1a1a2e', fg='white',
                                          bd=2, relief=tk.GROOVE)
        self.stats_frame.pack(fill=tk.X, pady=10)
        
        self.stats_label = tk.Label(self.stats_frame, text="", 
                                     font=('Arial', 10), bg='#1a1a2e', fg='#e94560')
        self.stats_label.pack(padx=15, pady=10)
    
    def create_records_table(self, parent):
        """Создание таблицы для отображения записей"""
        table_frame = tk.LabelFrame(parent, text="📋 Список записей", 
                                     font=('Arial', 11, 'bold'), bg='#1a1a2e', fg='white',
                                     bd=2, relief=tk.GROOVE)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        container = tk.Frame(table_frame, bg='#1a1a2e')
        container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ('date', 'temperature', 'precipitation', 'description', 'created_at')
        self.tree = ttk.Treeview(container, columns=columns, show='headings', height=12)
        
        self.tree.heading('date', text='📅 Дата')
        self.tree.heading('temperature', text='🌡️ Температура')
        self.tree.heading('precipitation', text='☔ Осадки')
        self.tree.heading('description', text='📝 Описание')
        self.tree.heading('created_at', text='🕐 Добавлено')
        
        self.tree.column('date', width=100, anchor=tk.CENTER)
        self.tree.column('temperature', width=80, anchor=tk.CENTER)
        self.tree.column('precipitation', width=80, anchor=tk.CENTER)
        self.tree.column('description', width=450)
        self.tree.column('created_at', width=140, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        delete_btn = tk.Button(table_frame, text="🗑️ Удалить выбранную запись", 
                               command=self.delete_record, bg='#e94560', fg='white',
                               font=('Arial', 10), padx=15, pady=3)
        delete_btn.pack(pady=5)
    
    def add_record(self):
        """Добавляет новую запись о погоде"""
        date = self.date_entry.get()
        temperature_str = self.temp_entry.get()
        description = self.desc_entry.get()
        precipitation = self.precipitation_var.get()
        
        if not temperature_str:
            messagebox.showerror("Ошибка", "Введите температуру!")
            return
        
        try:
            temperature = float(temperature_str)
        except ValueError:
            messagebox.showerror("Ошибка", "Температура должна быть числом!")
            return
        
        success, message = self.weather_manager.add_record(date, temperature, description, precipitation)
        
        if success:
            messagebox.showinfo("Успех", message)
            self.clear_input_fields()
            self.refresh_records_list()
            self.update_date_filter()
            self.update_statistics()
            self.status_var.set(f"✅ Добавлена запись за {date}")
        else:
            messagebox.showerror("Ошибка", message)
    
    def clear_input_fields(self):
        """Очищает поля ввода"""
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.temp_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.precipitation_var.set(False)
    
    def refresh_records_list(self):
        """Обновляет список записей с учётом фильтров"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        records = self.weather_manager.get_records()
        records = self.apply_filters_to_records(records)
        
        for record in records:
            precip_text = "🌧️ Да" if record.precipitation else "☀️ Нет"
            self.tree.insert('', tk.END, values=(
                record.date,
                f"{record.temperature}°C",
                precip_text,
                record.description,
                record.created_at
            ))
        
        self.status_var.set(f"📊 Найдено записей: {len(records)}")
    
    def apply_filters_to_records(self, records):
        """Применяет фильтры к записям"""
        filtered = records.copy()
        
        selected_date = self.date_filter_var.get()
        if selected_date != "Все даты":
            filtered = [r for r in filtered if r.date == selected_date]
        
        temp_filter = self.temp_filter_var.get()
        if temp_filter.strip():
            try:
                min_temp = float(temp_filter)
                filtered = [r for r in filtered if r.temperature >= min_temp]
            except ValueError:
                pass
        
        return filtered
    
    def apply_filters(self):
        """Применяет фильтры"""
        self.refresh_records_list()
        self.status_var.set("🔍 Фильтры применены")
    
    def reset_filters(self):
        """Сбрасывает фильтры"""
        self.date_filter_var.set("Все даты")
        self.temp_filter_var.set("")
        self.refresh_records_list()
        self.status_var.set("🔄 Фильтры сброшены")
    
    def delete_record(self):
        """Удаляет выбранную запись"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите запись для удаления!")
            return
        
        item = self.tree.item(selected[0])
        record_date = item['values'][0]
        
        if messagebox.askyesno("Подтверждение", f"Удалить запись за {record_date}?"):
            for i, record in enumerate(self.weather_manager.get_records()):
                if record.date == record_date:
                    success, message = self.weather_manager.remove_record(i)
                    if success:
                        messagebox.showinfo("Успех", message)
                    else:
                        messagebox.showerror("Ошибка", message)
                    break
        
        self.refresh_records_list()
        self.update_date_filter()
        self.update_statistics()
        self.status_var.set(f"🗑️ Удалена запись за {record_date}")
    
    def update_date_filter(self):
        """Обновляет список дат в фильтре"""
        dates = self.weather_manager.get_unique_dates()
        dates.insert(0, "Все даты")
        self.date_filter_combo['values'] = dates
        if self.date_filter_var.get() not in dates:
            self.date_filter_var.set("Все даты")
    
    def update_statistics(self):
        """Обновляет статистику"""
        stats = self.weather_manager.get_statistics()
        
        if stats['total'] == 0:
            stats_text = "📭 Нет записей. Добавьте первую запись о погоде!"
        else:
            stats_text = (f"📈 Записей: {stats['total']} | "
                         f"🌡️ Средняя: {stats['avg_temp']}°C | "
                         f"📊 Макс: {stats['max_temp']}°C | "
                         f"📉 Мин: {stats['min_temp']}°C | "
                         f"🌧️ Дождливых дней: {stats['rainy_days']}")
        
        self.stats_label.config(text=stats_text)