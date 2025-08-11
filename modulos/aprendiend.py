import tkinter as tk
from tkinter import ttk

class PhasmophobiaGuide:
    def __init__(self, root):
        self.root = root
        self.root.title("📓 Diario de Investigación - Phasmophobia")
        self.root.geometry("1200x700")
        self.root.configure(bg='#0a0a0f')
        
        # Configurar estilo para scrollbars minimalistas
        try:
            from tkinter import ttk
            style = ttk.Style()
            style.theme_use('default')
            style.configure("Custom.Vertical.TScrollbar",
                           background='#0a0a0f',
                           troughcolor='#1a1a1a',
                           activebackground='#0a0a0f',
                           bordercolor='#0a0a0f',
                           arrowcolor='#0a0a0f',
                           lightcolor='#0a0a0f',
                           darkcolor='#0a0a0f',
                           width=6,
                           relief='flat',
                           borderwidth=0)
            style.map("Custom.Vertical.TScrollbar",
                     background=[('disabled', '#0a0a0f')],
                     troughcolor=[('disabled', '#0a0a0f')],
                     bordercolor=[('disabled', '#0a0a0f')],
                     arrowcolor=[('disabled', '#0a0a0f')],
                     lightcolor=[('disabled', '#0a0a0f')],
                     darkcolor=[('disabled', '#0a0a0f')])
        except:
            pass
        
        # Variables para el estado de las evidencias
        self.evidence_states = {
            "EMF 5": "possible",  # possible, confirmed, impossible
            "SpiritBox": "possible",
            "Ultravioleta": "possible",
            "Orbes": "possible",
            "Temperaturas": "possible",
            "Dots": "possible",
            "Escritura": "possible"
        }
        
        self.current_section = "ghosts"
        self.setup_ui()
        
    def setup_ui(self):
        # Menú superior siempre visible
        self.menu_frame = tk.Frame(self.root, bg='#1a1a1a', relief='flat', bd=0)
        self.menu_frame.pack(fill='x', padx=8, pady=8)
        
        menu_buttons = [
            ("👻 Entidades", "ghosts"),
            ("🔧 Equipos", "tools"),
            ("💀 Artefactos", "cursed"),
            ("🏠 Expediciones", "locations"),
            ("📸 Evidencias", "evidence")
        ]
        
        for text, section in menu_buttons:
            btn = tk.Button(self.menu_frame, text=text, 
                           command=lambda s=section: self.show_section(s),
                           font=('Segoe UI', 11, 'bold'), fg='#e0e0e0', bg='#1a1a1a',
                           relief='flat', bd=0, padx=25, pady=12,
                           activebackground='#2d2d2d', activeforeground='#ffffff',
                           cursor='hand2')
            btn.pack(side='left', padx=3)
            
            # Resaltar botón activo
            if section == self.current_section:
                btn.config(bg='#2d2d2d', fg='#ffffff')
        
        # Contenido principal
        self.content_frame = tk.Frame(self.root, bg='#0a0a0f')
        self.content_frame.pack(fill='both', expand=True, padx=12, pady=12)
        
        # Inicializar secciones
        self.sections = {}
        self.setup_ghosts_section()
        self.setup_tools_section()
        self.setup_cursed_section()
        self.setup_locations_section()
        self.setup_evidence_section()
        
        # Mostrar sección inicial
        self.show_section("ghosts")
    
    def show_section(self, section):
        # Ocultar todas las secciones
        for sec in self.sections.values():
            sec.pack_forget()
        
        # Mostrar sección seleccionada
        self.sections[section].pack(fill='both', expand=True)
        self.current_section = section
        
        # Actualizar resaltado del menú
        for i, btn in enumerate(self.menu_frame.winfo_children()):
            if i == ["ghosts", "tools", "cursed", "locations", "evidence"].index(section):
                btn.config(bg='#2d2d2d', fg='#ffffff')
            else:
                btn.config(bg='#1a1a1a', fg='#e0e0e0')
    
    def setup_ghosts_section(self):
        frame = tk.Frame(self.content_frame, bg='#0a0a0f')
        
        # Título
        title_label = tk.Label(frame, text="👻 Registro de Entidades", 
                              font=('Courier New', 24, 'bold'), fg='#ffffff', bg='#0a0a0f')
        title_label.pack(pady=(0, 25))
        
        # Contenido principal
        content_frame = tk.Frame(frame, bg='#0a0a0f')
        content_frame.pack(fill='both', expand=True)
        
        # Panel izquierdo (búsqueda, evidencias y lista)
        left_panel = tk.Frame(content_frame, bg='#0a0a0f', width=350)
        left_panel.pack(side='left', fill='y', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        # Controles de búsqueda
        search_frame = tk.Frame(left_panel, bg='#0a0a0f')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="🔍 Buscar:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        search_label.pack(side='left')
        
        self.ghost_search_var = tk.StringVar()
        self.ghost_search_var.trace('w', self.filter_ghosts)
        search_entry = tk.Entry(search_frame, textvariable=self.ghost_search_var, 
                               font=('Arial', 10), width=20, relief='flat', bd=0,
                               bg='#1a1a1a', fg='#ffffff', insertbackground='#ffffff',
                               highlightthickness=0)
        search_entry.pack(side='left', padx=(10, 0))
        
        # Evidencias
        evidence_frame = tk.Frame(left_panel, bg='#0a0a0f')
        evidence_frame.pack(fill='x', pady=(0, 15))
        
        evidence_label = tk.Label(evidence_frame, text="📋 Evidencias:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        evidence_label.pack(anchor='w')
        
        evidence_grid_frame = tk.Frame(evidence_frame, bg='#0a0a0f')
        evidence_grid_frame.pack(fill='x', pady=(5, 0))
        
        self.ghost_evidence_vars = {}
        self.ghost_evidence_checkbuttons = {}
        evidences = ["EMF 5", "SpiritBox", "Escritura", "Ultravioleta", 
                    "Orbes", "Temperaturas", "Dots"]
        
        evidence_row1 = tk.Frame(evidence_grid_frame, bg='#0a0a0f')
        evidence_row1.pack(fill='x', pady=(0, 8))
        
        evidence_row2 = tk.Frame(evidence_grid_frame, bg='#0a0a0f')
        evidence_row2.pack(fill='x')
        
        for i, evidence in enumerate(evidences):
            var = tk.BooleanVar()
            self.ghost_evidence_vars[evidence] = var
            
            evidence_item_frame = tk.Frame(evidence_grid_frame, bg='#1a1a1a', relief='flat', bd=0, highlightthickness=0)
            
            if i < 4:
                evidence_item_frame.pack(in_=evidence_row1, side='left', padx=(0, 8), pady=3)
            else:
                evidence_item_frame.pack(in_=evidence_row2, side='left', padx=(0, 8), pady=3)
            
            # Botón principal de evidencia con contador integrado
            evidence_btn = tk.Button(evidence_item_frame, text=f"{evidence}\n(0)", 
                                   font=('Courier New', 9, 'bold'), fg='#e0e0e0', bg='#1a1a1a',
                                   relief='flat', bd=0, padx=8, pady=8,
                                   activebackground='#2d2d2d', activeforeground='#ffffff',
                                   cursor='hand2', command=lambda e=evidence: self.toggle_evidence_state(e),
                                   justify='center', highlightthickness=0)
            evidence_btn.pack(fill='x')
            
            self.ghost_evidence_checkbuttons[evidence] = {'btn': evidence_btn, 'frame': evidence_item_frame}
        
        # Botón limpiar
        clear_btn = tk.Button(left_panel, text="🗑️ Limpiar Filtros", 
                             command=self.clear_ghost_filters, font=('Courier New', 11, 'bold'),
                             bg='#2d2d2d', fg='#ffffff', relief='flat', bd=0,
                             activebackground='#404040', activeforeground='#ffffff',
                             padx=20, pady=8, cursor='hand2', highlightthickness=0)
        clear_btn.pack(anchor='w', pady=(10, 0))
        
        # Lista de fantasmas
        list_frame = tk.Frame(left_panel, bg='#0a0a0f')
        list_frame.pack(fill='both', expand=True, pady=(15, 0))
        
        title_frame = tk.Frame(list_frame, bg='#0a0a0f')
        title_frame.pack(pady=(0, 10))
        
        tk.Label(title_frame, text="Entidades:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f').pack(side='left')
        
        self.ghost_count_label = tk.Label(title_frame, text="24 entidades", font=('Courier New', 11, 'bold'), 
                                         fg='#00ff00', bg='#0a0a0f')
        self.ghost_count_label.pack(side='right')
        
        listbox_frame = tk.Frame(list_frame, bg='#0a0a0f')
        listbox_frame.pack(fill='both', expand=True)
        
        self.ghost_listbox = tk.Listbox(listbox_frame, font=('Arial', 10), 
                                       bg='#1a1a1a', fg='#ffffff', 
                                       selectbackground='#2d2d2d',
                                       selectforeground='#ffffff',
                                       relief='flat', borderwidth=0,
                                       highlightthickness=0)
        from tkinter import ttk
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', 
                                 command=self.ghost_listbox.yview,
                                 style="Custom.Vertical.TScrollbar")
        self.ghost_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.ghost_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.ghost_listbox.bind('<<ListboxSelect>>', self.show_ghost_details)
        
        # Panel derecho (detalles completos)
        details_frame = tk.Frame(content_frame, bg='#0a0a0f')
        details_frame.pack(side='right', fill='both', expand=True)
        
        details_label = tk.Label(details_frame, text="👻 Detalles de la Entidad:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        details_label.pack(pady=(0, 10))
        
        self.ghost_details_text = tk.Text(details_frame, font=('Arial', 10), 
                                         bg='#1a1a1a', fg='#ffffff',
                                         relief='flat', borderwidth=0,
                                         wrap='word', padx=15, pady=15,
                                         highlightthickness=0,
                                         spacing1=2, spacing2=1, spacing3=2)
        self.ghost_details_text.pack(fill='both', expand=True)
        
        self.sections["ghosts"] = frame
        self.load_ghosts_data()
        self.update_ghost_list()
    
    def toggle_evidence_state(self, evidence):
        """Cambia el estado de una evidencia: possible -> confirmed -> impossible -> possible"""
        states = ["possible", "confirmed", "impossible"]
        current_state = self.evidence_states[evidence]
        current_index = states.index(current_state)
        next_index = (current_index + 1) % len(states)
        self.evidence_states[evidence] = states[next_index]
        
        # Actualizar apariencia del botón
        self.update_evidence_button_appearance(evidence)
        
        # Actualizar filtros
        self.filter_ghosts()
    
    def update_evidence_button_appearance(self, evidence):
        """Actualiza la apariencia visual del botón de evidencia según su estado"""
        btn = self.ghost_evidence_checkbuttons[evidence]['btn']
        state = self.evidence_states[evidence]
        
        # Obtener el contador actual del texto del botón
        current_text = btn.cget("text")
        lines = current_text.split('\n')
        count_text = lines[1] if len(lines) > 1 else "(0)"
        
        # Extraer el número del contador
        count = 0
        if count_text.startswith("(") and count_text.endswith(")"):
            try:
                count = int(count_text[1:-1])
            except ValueError:
                count = 0
        
        # Remover símbolos de estado si existen
        evidence_name = evidence
        if evidence_name.startswith("✓ "):
            evidence_name = evidence_name[2:]
        elif evidence_name.startswith("✗ "):
            evidence_name = evidence_name[2:]
        
        # Aplicar atenuación visual si el contador es cero
        if count == 0:
            # Colores atenuados para evidencias sin posibilidades
            if state == "confirmed":
                btn.config(bg='#0d2d0d', fg='#666666', text=f"✓ {evidence_name}\n{count_text}")
            elif state == "impossible":
                btn.config(bg='#2d0d0d', fg='#666666', text=f"✗ {evidence_name}\n{count_text}")
            else:  # possible
                btn.config(bg='#0d0d0d', fg='#666666', text=f"{evidence_name}\n{count_text}")
        else:
            # Colores normales para evidencias con posibilidades
            if state == "confirmed":
                btn.config(bg='#1a4d1a', fg='#00ff00', text=f"✓ {evidence_name}\n{count_text}")
            elif state == "impossible":
                btn.config(bg='#4d1a1a', fg='#ff4444', text=f"✗ {evidence_name}\n{count_text}")
            else:  # possible
                btn.config(bg='#1a1a1a', fg='#e0e0e0', text=f"{evidence_name}\n{count_text}")
    
    def setup_tools_section(self):
        frame = tk.Frame(self.content_frame, bg='#0a0a0f')
        
        # Título
        title_label = tk.Label(frame, text="🔧 Inventario de Equipos", 
                              font=('Courier New', 24, 'bold'), fg='#ffffff', bg='#0a0a0f')
        title_label.pack(pady=(0, 25))
        
        # Controles de búsqueda
        controls_frame = tk.Frame(frame, bg='#0a0a0f')
        controls_frame.pack(fill='x', pady=(0, 20))
        
        search_frame = tk.Frame(controls_frame, bg='#0a0a0f')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="🔍 Buscar:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        search_label.pack(side='left')
        
        self.tool_search_var = tk.StringVar()
        self.tool_search_var.trace('w', self.filter_tools)
        search_entry = tk.Entry(search_frame, textvariable=self.tool_search_var, 
                               font=('Arial', 10), width=25, relief='flat', bd=0,
                               bg='#1a1a1a', fg='#ffffff', insertbackground='#ffffff',
                               highlightthickness=0)
        search_entry.pack(side='left', padx=(10, 0))
        
        # Contenido principal
        content_frame = tk.Frame(frame, bg='#0a0a0f')
        content_frame.pack(fill='both', expand=True)
        
        # Lista de herramientas
        list_frame = tk.Frame(content_frame, bg='#0a0a0f', width=300)
        list_frame.pack(side='left', fill='y', padx=(0, 15))
        list_frame.pack_propagate(False)
        
        title_frame = tk.Frame(list_frame, bg='#0a0a0f')
        title_frame.pack(pady=(0, 10))
        
        tk.Label(title_frame, text="Herramientas:", font=('Segoe UI', 13, 'bold'), 
                fg='#ffffff', bg='#0a0a0f').pack(side='left')
        
        self.tool_count_label = tk.Label(title_frame, text="16 herramientas", font=('Segoe UI', 11, 'bold'), 
                                         fg='#00ff00', bg='#0a0a0f')
        self.tool_count_label.pack(side='right')
        
        listbox_frame = tk.Frame(list_frame, bg='#0a0a0f')
        listbox_frame.pack(fill='both', expand=True)
        
        self.tool_listbox = tk.Listbox(listbox_frame, font=('Arial', 10), 
                                      bg='#1a1a1a', fg='#ffffff', 
                                      selectbackground='#2d2d2d',
                                      selectforeground='#ffffff',
                                      relief='flat', borderwidth=0,
                                      highlightthickness=0)
        from tkinter import ttk
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', 
                                 command=self.tool_listbox.yview,
                                 style="Custom.Vertical.TScrollbar")
        self.tool_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.tool_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tool_listbox.bind('<<ListboxSelect>>', self.show_tool_details)
        
        # Detalles
        details_frame = tk.Frame(content_frame, bg='#0a0a0f')
        details_frame.pack(side='right', fill='both', expand=True)
        
        details_label = tk.Label(details_frame, text="🔧 Detalles de la Herramienta:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        details_label.pack(pady=(0, 10))
        
        self.tool_details_text = tk.Text(details_frame, font=('Arial', 9), 
                                        bg='#1a1a1a', fg='#ffffff',
                                        relief='flat', borderwidth=0,
                                        wrap='word', padx=10, pady=10,
                                        highlightthickness=0)
        self.tool_details_text.pack(fill='both', expand=True)
        
        self.sections["tools"] = frame
        self.load_tools_data()
        self.update_tool_list()
    
    def setup_cursed_section(self):
        frame = tk.Frame(self.content_frame, bg='#0a0a0f')
        
        # Título
        title_label = tk.Label(frame, text="💀 Artefactos Malditos", 
                              font=('Courier New', 24, 'bold'), fg='#ffffff', bg='#0a0a0f')
        title_label.pack(pady=(0, 25))
        
        # Controles de búsqueda
        controls_frame = tk.Frame(frame, bg='#0a0a0f')
        controls_frame.pack(fill='x', pady=(0, 20))
        
        search_frame = tk.Frame(controls_frame, bg='#0a0a0f')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="🔍 Buscar:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        search_label.pack(side='left')
        
        self.cursed_search_var = tk.StringVar()
        self.cursed_search_var.trace('w', self.filter_cursed)
        search_entry = tk.Entry(search_frame, textvariable=self.cursed_search_var, 
                               font=('Arial', 10), width=25, relief='flat', bd=0,
                               bg='#1a1a1a', fg='#ffffff', insertbackground='#ffffff',
                               highlightthickness=0)
        search_entry.pack(side='left', padx=(10, 0))
        
        # Contenido principal
        content_frame = tk.Frame(frame, bg='#0a0a0f')
        content_frame.pack(fill='both', expand=True)
        
        # Lista de objetos malditos
        list_frame = tk.Frame(content_frame, bg='#0a0a0f', width=300)
        list_frame.pack(side='left', fill='y', padx=(0, 15))
        list_frame.pack_propagate(False)
        
        title_frame = tk.Frame(list_frame, bg='#0a0a0f')
        title_frame.pack(pady=(0, 10))
        
        tk.Label(title_frame, text="Artefactos:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f').pack(side='left')
        
        self.cursed_count_label = tk.Label(title_frame, text="6 artefactos", font=('Arial', 10, 'bold'), 
                                          fg='#00ff00', bg='#0a0a0f')
        self.cursed_count_label.pack(side='right')
        
        listbox_frame = tk.Frame(list_frame, bg='#0a0a0f')
        listbox_frame.pack(fill='both', expand=True)
        
        self.cursed_listbox = tk.Listbox(listbox_frame, font=('Arial', 10), 
                                        bg='#1a1a1a', fg='#ffffff', 
                                        selectbackground='#2d2d2d',
                                        selectforeground='#ffffff',
                                        relief='flat', borderwidth=0,
                                        highlightthickness=0)
        from tkinter import ttk
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', 
                                 command=self.cursed_listbox.yview,
                                 style="Custom.Vertical.TScrollbar")
        self.cursed_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.cursed_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.cursed_listbox.bind('<<ListboxSelect>>', self.show_cursed_details)
        
        # Detalles
        details_frame = tk.Frame(content_frame, bg='#0a0a0f')
        details_frame.pack(side='right', fill='both', expand=True)
        
        details_label = tk.Label(details_frame, text="💀 Detalles del Artefacto:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        details_label.pack(pady=(0, 10))
        
        self.cursed_details_text = tk.Text(details_frame, font=('Arial', 9), 
                                          bg='#1a1a1a', fg='#ffffff',
                                          relief='flat', borderwidth=0,
                                          wrap='word', padx=10, pady=10,
                                          highlightthickness=0)
        self.cursed_details_text.pack(fill='both', expand=True)
        
        self.sections["cursed"] = frame
        self.load_cursed_data()
        self.update_cursed_list()
    
    def setup_locations_section(self):
        frame = tk.Frame(self.content_frame, bg='#0a0a0f')
        
        # Título
        title_label = tk.Label(frame, text="🏠 Localizaciones", 
                              font=('Courier New', 24, 'bold'), fg='#ffffff', bg='#0a0a0f')
        title_label.pack(pady=(0, 25))
        
        # Controles de búsqueda
        controls_frame = tk.Frame(frame, bg='#0a0a0f')
        controls_frame.pack(fill='x', pady=(0, 20))
        
        search_frame = tk.Frame(controls_frame, bg='#0a0a0f')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="🔍 Buscar:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        search_label.pack(side='left')
        
        self.location_search_var = tk.StringVar()
        self.location_search_var.trace('w', self.filter_locations)
        search_entry = tk.Entry(search_frame, textvariable=self.location_search_var, 
                               font=('Arial', 10), width=25, relief='flat', bd=0,
                               bg='#1a1a1a', fg='#ffffff', insertbackground='#ffffff',
                               highlightthickness=0)
        search_entry.pack(side='left', padx=(10, 0))
        
        # Contenido principal
        content_frame = tk.Frame(frame, bg='#0a0a0f')
        content_frame.pack(fill='both', expand=True)
        
        # Lista de localizaciones
        list_frame = tk.Frame(content_frame, bg='#0a0a0f', width=300)
        list_frame.pack(side='left', fill='y', padx=(0, 15))
        list_frame.pack_propagate(False)
        
        title_frame = tk.Frame(list_frame, bg='#0a0a0f')
        title_frame.pack(pady=(0, 10))
        
        tk.Label(title_frame, text="Localizaciones:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f').pack(side='left')
        
        self.location_count_label = tk.Label(title_frame, text="11 localizaciones", font=('Arial', 10, 'bold'), 
                                             fg='#00ff00', bg='#0a0a0f')
        self.location_count_label.pack(side='right')
        
        listbox_frame = tk.Frame(list_frame, bg='#0a0a0f')
        listbox_frame.pack(fill='both', expand=True)
        
        self.location_listbox = tk.Listbox(listbox_frame, font=('Arial', 10), 
                                          bg='#1a1a1a', fg='#ffffff', 
                                          selectbackground='#2d2d2d',
                                          selectforeground='#ffffff',
                                          relief='flat', borderwidth=0,
                                          highlightthickness=0)
        from tkinter import ttk
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', 
                                 command=self.location_listbox.yview,
                                 style="Custom.Vertical.TScrollbar")
        self.location_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.location_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.location_listbox.bind('<<ListboxSelect>>', self.show_location_details)
        
        # Detalles
        details_frame = tk.Frame(content_frame, bg='#0a0a0f')
        details_frame.pack(side='right', fill='both', expand=True)
        
        details_label = tk.Label(details_frame, text="🏠 Detalles de la Localización:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        details_label.pack(pady=(0, 10))
        
        self.location_details_text = tk.Text(details_frame, font=('Arial', 9), 
                                            bg='#1a1a1a', fg='#ffffff',
                                            relief='flat', borderwidth=0,
                                            wrap='word', padx=10, pady=10,
                                            highlightthickness=0)
        self.location_details_text.pack(fill='both', expand=True)
        
        self.sections["locations"] = frame
        self.load_locations_data()
        self.update_location_list()
    
    def setup_evidence_section(self):
        frame = tk.Frame(self.content_frame, bg='#0a0a0f')
        
        # Título
        title_label = tk.Label(frame, text="📸 Evidencias Recolectadas", 
                              font=('Courier New', 24, 'bold'), fg='#ffffff', bg='#0a0a0f')
        title_label.pack(pady=(0, 25))
        
        # Controles de búsqueda
        controls_frame = tk.Frame(frame, bg='#0a0a0f')
        controls_frame.pack(fill='x', pady=(0, 20))
        
        search_frame = tk.Frame(controls_frame, bg='#0a0a0f')
        search_frame.pack(fill='x', pady=(0, 15))
        
        search_label = tk.Label(search_frame, text="🔍 Buscar:", font=('Segoe UI', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        search_label.pack(side='left')
        
        self.evidence_search_var = tk.StringVar()
        self.evidence_search_var.trace('w', self.filter_evidence)
        search_entry = tk.Entry(search_frame, textvariable=self.evidence_search_var, 
                               font=('Arial', 10), width=25, relief='flat', bd=0,
                               bg='#1a1a1a', fg='#ffffff', insertbackground='#ffffff',
                               highlightthickness=0)
        search_entry.pack(side='left', padx=(10, 0))
        
        # Contenido principal
        content_frame = tk.Frame(frame, bg='#0a0a0f')
        content_frame.pack(fill='both', expand=True)
        
        # Lista de evidencias
        list_frame = tk.Frame(content_frame, bg='#0a0a0f', width=300)
        list_frame.pack(side='left', fill='y', padx=(0, 15))
        list_frame.pack_propagate(False)
        
        title_frame = tk.Frame(list_frame, bg='#0a0a0f')
        title_frame.pack(pady=(0, 10))
        
        tk.Label(title_frame, text="Evidencias:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f').pack(side='left')
        
        self.evidence_count_label = tk.Label(title_frame, text="7 evidencias", font=('Arial', 10, 'bold'), 
                                            fg='#00ff00', bg='#0a0a0f')
        self.evidence_count_label.pack(side='right')
        
        listbox_frame = tk.Frame(list_frame, bg='#0a0a0f')
        listbox_frame.pack(fill='both', expand=True)
        
        self.evidence_listbox = tk.Listbox(listbox_frame, font=('Arial', 10), 
                                          bg='#1a1a1a', fg='#ffffff', 
                                          selectbackground='#2d2d2d',
                                          selectforeground='#ffffff',
                                          relief='flat', borderwidth=0,
                                          highlightthickness=0)
        from tkinter import ttk
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', 
                                 command=self.evidence_listbox.yview,
                                 style="Custom.Vertical.TScrollbar")
        self.evidence_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.evidence_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.evidence_listbox.bind('<<ListboxSelect>>', self.show_evidence_details)
        
        # Detalles
        details_frame = tk.Frame(content_frame, bg='#0a0a0f')
        details_frame.pack(side='right', fill='both', expand=True)
        
        details_label = tk.Label(details_frame, text="📸 Detalles de la Evidencia:", font=('Arial', 12, 'bold'), 
                fg='#ffffff', bg='#0a0a0f')
        details_label.pack(pady=(0, 10))
        
        self.evidence_details_text = tk.Text(details_frame, font=('Arial', 9), 
                                            bg='#1a1a1a', fg='#ffffff',
                                            relief='flat', borderwidth=0,
                                            wrap='word', padx=10, pady=10,
                                            highlightthickness=0)
        self.evidence_details_text.pack(fill='both', expand=True)
        
        self.sections["evidence"] = frame
        self.load_evidence_data()
        self.update_evidence_list()
    
    def is_evidence_obligatory(self, ghost_name, evidence):
        """Determina si una evidencia es obligatoria para un fantasma específico"""
        obligatory_evidence = {
            "Moroi": ["SpiritBox"],
            "Deogen": ["SpiritBox"],
            "Hantu": ["Temperaturas"],
            "Obake": ["Ultravioleta"],
            "Goryo": ["Dots"],
            "Mimico": ["Orbes"]
        }
        
        if ghost_name in obligatory_evidence:
            return evidence in obligatory_evidence[ghost_name]
        return False
    
    def is_false_evidence(self, ghost_name, evidence):
        """Determina si una evidencia es falsa para un fantasma específico"""
        false_evidence = {
            "Mimico": ["Orbes"]
        }
        
        if ghost_name in false_evidence:
            return evidence in false_evidence[ghost_name]
        return False
    
    def get_evidence_icon(self, evidence):
        """Retorna el icono específico para cada tipo de evidencia"""
        evidence_icons = {
            "EMF 5": "📡",
            "SpiritBox": "📻",
            "Ultravioleta": "👆",
            "Orbes": "👻",
            "Temperaturas": "🌡️",
            "Dots": "💡",
            "Escritura": "📖"
        }
        return evidence_icons.get(evidence, "🔍")
    
    def load_ghosts_data(self):
        self.ghosts_data = {
            "Espiritu": {
                "evidencia": ["EMF 5", "SpiritBox", "Escritura"],
                "descripcion": "El fantasma más común y básico.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Al purificar su zona con incienso tarda 3 minutos"],
                "consejos": ["Es el único fantasma que cuando estamos por debajo del 25% de cordura y realiza ataques cada 25 segundos, al purificar su zona con incienso tarda 3 minutos en atacar nuevamente (mientras los demás tardarían menos de 1:30 minutos).", "Para hacer la prueba del espíritu es necesario bajar la cordura hasta que realice ataques continuos.", "Este fantasma camina mucho por todos lados, puede dar confusión saber en qué habitación está."]
            },
            "Espectro": {
                "evidencia": ["EMF 5", "SpiritBox", "Dots"],
                "descripcion": "No puede pisar sal.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "Puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["No pisa sal", "Puede realizar teletransportes hacia su objetivo"],
                "consejos": ["Si no deja huellas en la sal, es un Espectro.", "Este fantasma nunca pisará sal y siempre se alejará de ella, así que tampoco la traspasará.", "Puede realizar teletransportes hacia su objetivo, esté donde esté del mapa, probocando EMF 2."]
            },
            "Ente": {
                "evidencia": ["SpiritBox", "Ultravioleta", "Dots"],
                "descripcion": "No sale en las fotos",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Desaparece al tomarle foto", "Mirarlo baja mucha cordura", "PARPADEO lento en cacería, casi no se ve"],
                "consejos": ["Si desaparece al tomarle foto, es un Ente.", "Parpadeo lento, no se ve bien.","Es el único fantasma que cuando saquemos una foto en un evento de aparición desaparecerá la imagen pero seguirá su música.", "Se mueve a donde tu estas sin interacción da EMF 2. (parece la habilidad del espectro)" "En el círculo maldito pasa igual, desaparece al realizar una fotografía.", "En el libro nos tiene que salir la imagen limpia, sin interferencias ni fantasma, pero abajo poner que fue una foto fantasma.", "Fantasma de seguimiento, poner sensores para comprobar que viene y va desde su habitación."]
            },
            "Poltergeist": {
                "evidencia": ["SpiritBox", "Ultravioleta", "Escritura"],
                "descripcion": "Puede lanzar varios objetos a la vez.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Lanza varios objetos a la vez","Én cacería mueve objetos cada 0,5 segundos. (el resto mueve cada 0.5 s al 50%) "],
                "consejos": ["Si hay muchos objetos lanzados juntos, es Poltergeist.", "Es el único fantasma que puede mover más de 1 objeto a la vez.", "Y es el que los lanza más fuerte (3m). En ataque se puede observar que los lanza todos y con gran fuerza.", "Cada vez que mueve un objeto cerca de una persona le quita un poco de cordura.", "Cuando hace su habilidad quita cordura por cada objeto movido."]
            },
            "Banshee": {
                "evidencia": ["Ultravioleta", "Orbes", "Dots"],
                "descripcion": "Persigue a un solo objetivo a la vez, te sigue a donde vas sin cacería. Grito especifico por micrófono parabólico",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Solo caza a un jugador a la vez", "Lo sigue con bastante frecuencia","Canto especifico por parabólico"],
                "consejos": ["Si solo muere una persona en caza, puede ser Banshee.", "Solo puede atacar a una persona, su target, el cual fija desde un principio.", "Solo atacará cuando la cordura de su target baje del 50%.", "Si su target está fuera actúa como un fantasma normal y ataca a todos.", "Fantasma de seguimiento, no va entre plantas a no ser que su habitación sea la única de esa planta.", "Con la antena parabólica puedes escuchar un sonido único de la banshee para saber que es ella.", "Solo afecta incienso de objetivo", "Más probabilidad de cantar en aparición"]
            },
            "Jinn": {
                "evidencia": ["EMF 5", "Ultravioleta", "Temperaturas"],
                "descripcion": "Más rápido si esta lejos con cuadro encendido",
                "velocidad": "Normal (1.7 m/s) / Rápido (2.5 m/s) lejos con cuadro encendido",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Velocidad x1.5 lejos con cuadro ON", "Nunca apagará el cuadro eléctrico", "Interactua con cuadro (EMF) sin apagarlo"],
                "consejos": ["Si apagas la luz, se vuelve lento.", "Nunca apagará el cuadro eléctrico. Si en alguna partida os pasa, cuando acabéis, cerrar el lobby y crear uno nuevo.", "Una de sus habilidades es quitar un 25% de cordura al interactuar con el cuadro eléctrico sin desconectarlo.", "Se puede saber si te la realizó, poniendo un EMF en el cuadro eléctrico y sin desconectarlo suene.", "Tiene una habilidad que con el cuadro eléctrico encendido puede acelerar al ver a su objetivo, cuanto más lejos esté su objetivo más acelerará."]
            },
            "Pesadilla": {
                "evidencia": ["SpiritBox", "Orbes", "Escritura"],
                "descripcion": "Ataca antes en la oscuridad",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "60% con luces apagadas, 40% con luces encendidas",
                "habilidades": ["Caza más fácil en la oscuridad", "Es el único fantasma que nunca encenderá una luz", "Busca habitación sin luz", "Apaga luz enseguida de que la enciendas"],
                "consejos": ["Si apagas la luz, puede cazar antes.", "Rompe más luces que el resto", "Es el único fantasma que nunca encenderá una luz.", "Si enciendes la luz de la habitación donde está en ese momento, buscará la habitación cercana sin luz","Desde el parche de agosto de 2023 la pesadilla puede encender TV y PC."]
            },
            "Revenant": {
                "evidencia": ["Orbes", "Temperaturas", "Escritura"],
                "descripcion": "Muy lento si no ve a nadie, muy rápido si ve a alguien.",
                "velocidad": "0.75 m/s sin ver / 3 m/s si ve a alguien",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Extremadamente rápido si ve a alguien","El más lento cuando no te ve"],
                "consejos": ["Si te escondes, se vuelve muy lento.", "El % de aceleración al ver a alguien es inferior al resto."]
            },
            "Sombra": {
                "evidencia": ["EMF 5", "Temperaturas", "Escritura"],
                "descripcion": "Muy tímido, menos actividad con gente cerca.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "35%",
                "habilidades": ["Menos actividad con varios jugadores cerca", "0% posibilidad de hacer aparición con 100% de cordura","En circulo invocación y caja música es el único que se puede manifestar en modo sombra"],
                "consejos": ["Si hay poca actividad con grupo, puede ser Sombra.", "35% de cordura para atacar.", "0% posibilidad de hacer aparición con 100% de cordura.", "Porcentaje mayor de que sus apariciones sean modo sombra y de manifestación modo humo con susurro."]
            },
            "Demonio": {
                "evidencia": ["Ultravioleta", "Temperaturas", "Escritura"],
                "descripcion": "Puede cazar con más cordura que otros.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "100% si utiliza su habilidad, 70% de normal",
                "habilidades": ["Caza con más cordura", "La posibilidad de caza después de un ataque es en 20 segundos un nuevo ataque en vez de en 25 como el resto","Radio de crucifijos mayor", "Tiempo incienso en habitación menor"],
                "consejos": ["Si caza con cordura alta, puede ser Demonio.", "100% si utiliza su habilidad, 70% de normal.", "La posibilidad de caza después de un ataque es en 20 segundos un nuevo ataque en vez de en 25 como el resto de fantasmas.", "El incienso evita el ataque en 60 segundos en vez de lo normal que serían 90 segundos.", "Rango para comerse el crucifijo, mayor.", "El % de aceleración al ver a alguien es inferior al resto."]
            },
            "Yurei": {
                "evidencia": ["Orbes", "Temperaturas", "Dots"],
                "descripcion": "Drena más cordura y cierra puertas.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Drena más cordura", "Cierra puertas", "Incienso en habitación lo encierra"],
                "consejos": ["Si ves puertas cerrarse solas, puede ser Yurei.","Al echar incienso en su habitación se queda encerrado 1:30"]
            },
            "Oni": {
                "evidencia": ["EMF 5", "Temperaturas", "Dots"],
                "descripcion": "Muy activo con grupos, lanza objetos lejos.  ",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Lanza objetos lejos", "Más activo con grupos","No crea manifestación humo","PARPADEO más frecuente, se ve muy bién en cacería"],
                "consejos": ["Si lanza objetos lejos y hay mucha actividad, puede ser Oni.","Más probablidad de manifestaciones totalmente físicas y si choca contigo te baja un 20% de cordura, en vez de 10% que baja el resto", "No puede crear manifestación humo con aspiración"]
            },
            "Yokai": {
                "evidencia": ["SpiritBox", "Orbes", "Dots"],
                "descripcion": "Más agresivo si hablas cerca.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "80% si alguien habla cerca de su radio de ataque, 50% sin su habilidad",
                "habilidades": ["Caza si hablas cerca", "Rango de escucha reducido en caza (10m)", "Se molestan si hablas cerca de él y atacan desde el 80% de cordura si hablas a 3 metros de él"],
                "consejos": ["Si hablas y caza, puede ser Yokai.", "Se molestan si hablas cerca de él y atacan desde el 80% de cordura si hablas a 3 metros de él.", "También es fácil descubrirlos en ataque ya que están sordos si hablas a una distancia prudente no te escucharán.", "Si hablas estando cerca sí."]
            },
            "Hantu": {
                "evidencia": ["Ultravioleta", "Orbes", "Temperaturas"],
                "descripcion": "Más rápido en frío, más lento en calor. ",
                "velocidad": "2.7 m/s en frío, 1.4 m/s en calor",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["TEMPERATURAS obligatoria","Velocidad depende de la temperatura","Tira baho en cacería con plomos bajados","En cacería velocidad depende de temperatura, más frio = más rápido","Baja los plomos con más frecuencia"],
                "consejos": ["Si es muy rápido en frío, puede ser Hantu.", "Cuanto más frío haga en las habitaciones más rápido se moverá en ataque.", "Suele tirar mucho los plomos de la casa.", "Es OBLIGATORIO la prueba de las Temperaturas heladas en pesadilla para que sea un Hantu."]
            },
            "Goryo": {
                "evidencia": ["EMF 5", "Ultravioleta", "Dots"],
                "descripcion": "Solo aparece en DOTS por cámara y sin gente cerca.",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["DOTS obligatoria","Solo Dots por cámara y sin gente","No cambia habitación", "No se suele ir lejos de su habitación"],
                "consejos": ["Si solo ves Dots por cámara, es Goryo.","Es el único que no cambia de habitación y tampoco se suelen alejar de ella", "Es el único fantasma que solo se podrá ver si tiene la prueba Dots desde el camión y sin nadie dentro de la habitación, o desde fuera de la habitación con una cámara en la mano.", "Es OBLIGATORIO la prueba del Dots en pesadilla para que sea un Goryo. No puede ser la prueba oculta."]
            },
            "Myling": {
                "evidencia": ["EMF 5", "Ultravioleta", "Escritura"],
                "descripcion": "Pasos muy silenciosos",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Pasos solo se oyen cerca","Solo se oyen a partir de 10m (normal son 20m).","Más sonidos paranormales"],
                "consejos": ["Si solo oyes pasos muy cerca, puede ser Myling.", "Antes de realizar caza, realiza muchos eventos de aparición e interactúa mucho.", "En ataque a no ser que esté muy próximo a ti, no se escucharán sus pasos ni su voz nunca.","Mucha más frecuencia de sonidos con el micrófono parabólico"]
            },
            "Onryo": {
                "evidencia": ["SpiritBox", "Orbes", "Temperaturas"],
                "descripcion": "Caza tras apagar velas",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "100% si apaga alguna fuente de fuego, vela, mechero. 60% sin su habilidad",
                "habilidades": ["Intenta empezar cacería cada 3 velas que apaga.", "Apaga velas en vez de crucifijo"],
                "consejos": ["Si caza tras apagar velas, es Onryo.", "100% si apaga alguna fuente de fuego, vela, mechero. 60% sin su habilidad.", "Tiene una habilidad especial, que pudiendo apagar una vela o mechero realiza un ataque desde cualquier cordura promedio.", "No atacará aunque se esté a 0% de cordura si hay velas donde esté.", "Es muy útil poner todo lleno de velas encendidas, para ver si deja de atacar cuando no haya cordura.", "También poner el crucifijo debajo de una vela y ver si se lo come solo cuando apaga la vela."]
            },
            "Gemelos": {
                "evidencia": ["EMF 5", "SpiritBox", "Temperaturas"],
                "descripcion": "Dos entidades, pueden interactuar en lugares distintos.",
                "velocidad": "Normal (1.7 m/s) +-10$ cada gemelo",
                "parapedos": "No pueden atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["Interacciones en lugares distintos con un desfase de algo menos de un segundo"," Cacería siempre empieza en la habitación del gemelo principal (crucifijos ahi las evitan 100%)","Gemelo principal dará evicencias normal, el secundario solo MF5"],
                "consejos": ["Si hay actividad en dos lugares, pueden ser Gemelos. El 'gemelo' puede dar solo puede dar la evicencia EMF5", "Tocan cosas casi al mismo tiempo y es fácil reconocerlos por ello.", "Suelen estar en habitaciones separadas y con un sensor de sonido te da la misma cantidad de volumen a la vez.", "En profesional la gráfica nos da una pequeña curva característica de tocar dos objetos casi a la vez."]
            },
            "Raiju": {
                "evidencia": ["EMF 5", "Orbes", "Dots"],
                "descripcion": "Más rápido cerca de equipos electrónicos encendidos.",
                "velocidad": "2.5 m/s cerca de equipos, 1.7 m/s normal",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "65% con 1 aparato electrónico. Sin objeto electrónico en su zona, 50%",
                "habilidades": ["Velocidad x1.5 cerca de equipos encendidos (6m)"],
                "consejos": ["Si hay equipos y es rápido, puede ser Raiju.", "Solo hace falta 1 aparato electrónico para que realice un ataque al 65%, si no hubiese aparatos electrónicos, atacaría desde el 50%.", "Es fácil de reconocer, si pones algún aparato electrónico encendido cerca tuya en algún escondite, al pasar por ahí escucharás como acelera los pasos.", "Afecta: cámara de video en trípode, aparatos electrónicos encendidos, sensor de movimiento colocados y sensores de sonidos colocados.", "No afectan: luces de la casa, cuadro eléctrico, aparatos electrónicos apagados, cámaras en el suelo tiradas."]
            },
            "Obake": {
                "evidencia": ["EMF 5", "Ultravioleta", "Orbes"],
                "descripcion": "Deja huellas especiales, , se borra antes",
                "velocidad": "Normal (1.7 m/s)",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["ULTRAVIOLETA obligatoria", "Huellas especiales y desaparecen rápido", "75% de dejar huella (resto fantasmas 100%)" , "Único que cambia de forma en medio de la cacería."],
                "consejos": ["Si ves huellas raras o desaparecen rápido, es Obake.", "Es el único fantasma que deja una huella de 6 dedos.", "No siempre deja la de 6 dedos, tiene una probabilidad baja de dejarla.", "También es el único fantasma que teniendo huellas no las deja siempre que hay interacción.", "Es OBLIGATORIO la prueba de las Ultravioleta en pesadilla para que sea un Obake. No puede ser la prueba oculta."]
            },
            "Mimico": {
                "evidencia": ["SpiritBox", "Ultravioleta", "Temperaturas"],
                "descripcion": "Imita a otros fantasmas.",
                "velocidad": "Variable (depende del fantasma que imite)",
                "parapedos": "Variable (depende del fantasma que imite)",
                "cordura_ataque": "Variable (depende del fantasma que imite). Si no está imitando a nadie 50%",
                "habilidades": ["Orbes obligatoria","Las orbes no son evidencia, dará el número de evidencías según ajuste de dificultad y además orbes","Imita otros fantasmas en comportamiento y ataque","Cambia de fantasma imitado durante la partida"],
                "consejos": ["Si tienes las evidencias de tu dificultad más orbes, es Mimico.", "Puede imitar cualquier fantasma. Cambia de fantasma en un intervalo de 35 segundos a 2 minutos.", "Puede volver a ser algún fantasma que ya haya imitado.", "Es OBLIGATORIO la prueba de los Orbes espectrales (aunque son falsos, no es una prueba de él) en pesadilla para que sea un Mímico. No puede ser la prueba oculta."]
            },
            "Moroi": {
                "evidencia": ["SpiritBox", "Temperaturas", "Escritura"],
                "descripcion": "Más rápido con cordura baja",
                "velocidad": "Normal (1.7 m/s) / Rápido (2.5 m/s) con cordura baja",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "50%",
                "habilidades": ["SPIRIT BOX obligatoria","Más rápido con cordura baja", "Maldice al hablarle (resta cordura de golpe)", "El incienso le afecta 12 segundos (normal 6)"],
                "consejos": ["Si baja mucho la cordura al hablar, es Moroi.", "El incienso le afecta 12 segundos, cuando al resto de fantasmas es 6 segundos.", "Pone una maldición y baja la cordura si te responde por la spirit o parabólico.", "Se para momentáneamente si sales de la casa.", "Se quita al tomar pastillas de cordura.", "Cuanto menos cordura promedio haya, más velocidad tendrá el fantasma."]
            },
            "Deogen": {
                "evidencia": ["SpiritBox", "Dots", "Escritura"],
                "descripcion": "Siempre sabe dónde estás, pero es muy lento cerca de ti.",
                "velocidad": "0.4 m/s cerca, 1 m/s lejos",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "40%",
                "habilidades": ["SPIRIT BOX obligatoria","Siempre sabe tu ubicación, no sirve de nada esconderse", "Muy lento cerca", "Hadeo especial en Spirit Box","No tiene % de aceleración al ver a alguien"],
                "consejos": ["Si no puedes esconderte y es muy lento, es Deogen.", "Cuanto más lejos esté de ti más corre.", "Si estás próximo a él y vas dando paso a paso caminando puedes evitar que te alcance ya que es muy lento cuanto más próximo a ti esté.", "Cuando fija un target solo va detrás de esa persona, aunque el resto pase cerca, no les atacará, pero si cualquiera se cruza lo matará.", "Su velocidad no aumenta al ir en línea recta mientras te persigue.", "Ataca desde el 40% de cordura.", "Por la Spirit Box hace un sonido exclusivo de aliento."]
            },
            "Thaye": {
                "evidencia": ["Orbes", "Dots", "Escritura"],
                "descripcion": "Se debilita con el tiempo, muy activo al principio.",
                "velocidad": "Normal (1.7 m/s) / Lento (1 m/s) con edad",
                "parapedos": "No puede atravesar paredes",
                "cordura_ataque": "75% si no ha envejecido nada, puede envejecer más de 10 veces, perdiendo % de ataque de cordura y de velocidad en cada ocasión",
                "habilidades": ["Se debilita con el tiempo (si hay gente en su habitación)", "No tiene % de aceleración al ver a alguien", "La tabla Oiuja te dará edades diferentes durante la partida"],
                "consejos": ["Si es muy activo al principio y luego no, es Thaye.", "75% si no ha envejecido nada, puede envejecer más de 10 veces, perdiendo % de ataque de cordura y de velocidad en cada ocasión.", "Hay que estar cerca de él cuando vaya a envejecer que lo suele hacer entre 1 y 2 minutos de tiempo.", "No tiene % de aceleración al ver a alguien.", "Cuanto más tiempo pases en su habitación más rápido envejece y menos ataques realizará.", "Su rango de ataque es desde el 75% cuando no se ha pasado nada de tiempo en su habitación hasta el 15% que atacaría siempre.", "Envejece hasta en 10 ocasiones, bajando su cordura de ataque, apariciones y su velocidad cada vez que envejece.", "Hay que estar próximo a él cuando envejece, lo hace cada 1 minuto/2 minutos en 10 golpes."]
            }
        }
    
    def load_tools_data(self):
        self.tools_data = {
            "Lector EMF": {
                "descripcion": "Detector de campos electromagnéticos que identifica actividad paranormal mediante la medición de campos electromagnéticos anómalos.",
                "niveles": {
                    "Nivel 1": "Detecta EMF 2-5, sin indicador visual, solo lectura numérica en pantalla. Rango de detección: 3 metros. Batería: 1 hora.",
                    "Nivel 2": "Detecta EMF 2-5, con indicador visual (luz LED) y sonoro (pitido). Rango de detección: 5 metros. Batería: 2 horas. Incluye memoria de lecturas.",
                    "Nivel 3": "Detecta EMF 2-5, con indicador visual, sonoro y vibración. Rango de detección: 7 metros. Batería: 4 horas. Incluye memoria de lecturas y alerta automática."
                },
                "uso": "Acercar a áreas donde el fantasma interactúa, especialmente interruptores, puertas y objetos movidos",
                "evidencia": "EMF 5 indica actividad paranormal definitiva",
                "consejos": ["Úsalo cerca de interruptores, puertas y objetos movidos", "EMF 5 es evidencia clave para identificar fantasmas", "El fantasma debe interactuar físicamente para activarlo", "Algunos fantasmas como Obake pueden dejar EMF 5 falsos", "Útil para detectar interacciones a distancia"]
            },
            "Termómetro": {
                "descripcion": "Termómetro digital que mide la temperatura ambiente para detectar actividad paranormal mediante cambios bruscos de temperatura.",
                "niveles": {
                    "Nivel 1": "Lectura digital básica, precisión ±2°C. Rango: -10°C a 50°C. Tiempo de respuesta: 3 segundos. Sin alertas.",
                    "Nivel 2": "Lectura digital mejorada, precisión ±1°C. Rango: -20°C a 60°C. Tiempo de respuesta: 2 segundos. Incluye alerta visual y sonora.",
                    "Nivel 3": "Lectura digital con alerta de temperatura baja, precisión ±0.5°C. Rango: -30°C a 70°C. Tiempo de respuesta: 1 segundo. Alarma sonora y visual. Incluye memoria de temperaturas."
                },
                "uso": "Medir temperatura en diferentes habitaciones para identificar la sala del fantasma",
                "evidencia": "Temperaturas bajo cero (-10°C o menos) indican presencia del fantasma",
                "consejos": ["Busca habitaciones con temperatura muy baja", "La sala del fantasma suele estar más fría", "Las temperaturas pueden cambiar rápidamente", "Hantu hace que las habitaciones se enfríen más rápido", "Útil para identificar la ubicación del fantasma"]
            },
            "SpiritBox": {
                "descripcion": "Dispositivo de comunicación que permite establecer contacto directo con el fantasma mediante ondas de radio modificadas.",
                "niveles": {
                    "Nivel 1": "Comunicación básica, sin filtros de ruido. Frecuencias: 1-5. Rango: 5 metros. Batería: 30 minutos. Sin indicadores.",
                    "Nivel 2": "Comunicación con filtro de ruido automático. Frecuencias: 1-10. Rango: 7 metros. Batería: 45 minutos. Indicador de actividad y respuesta.",
                    "Nivel 3": "Comunicación con filtro y indicador de respuesta. Frecuencias: 1-15. Rango: 10 metros. Batería: 60 minutos. Reconocimiento de voz mejorado y múltiples respuestas."
                },
                "uso": "Hacer preguntas al fantasma en la oscuridad total, cerca de su sala",
                "evidencia": "Respuestas del fantasma confirman su presencia y tipo",
                "consejos": ["Funciona mejor en la oscuridad total", "Haz preguntas específicas como '¿Dónde estás?'", "Algunos fantasmas son más comunicativos que otros", "Deogen hace un sonido de aliento exclusivo", "Moroi y Deogen tienen SpiritBox obligatorio", "Útil para identificar fantasmas específicos"]
            },
            "Escritura": {
                "descripcion": "Libro especial donde el fantasma puede manifestar su presencia mediante escritura automática o marcas.",
                "niveles": {
                    "Nivel 1": "Libro básico, sin protección. 50 páginas. Tiempo de respuesta: 5-10 minutos. Sin notificaciones. Sin protección.",
                    "Nivel 2": "Libro con tapa dura, mayor durabilidad. 75 páginas. Tiempo de respuesta: 3-7 minutos. Indicador de actividad. Protección básica.",
                    "Nivel 3": "Libro con tapa dura y páginas especiales. 100 páginas. Tiempo de respuesta: 1-5 minutos. Notificación automática y sensor de movimiento. Protección avanzada."
                },
                "uso": "Colocar en la sala del fantasma y esperar a que aparezca escritura o marcas",
                "evidencia": "Escritura en el libro confirma actividad paranormal y tipo de fantasma",
                "consejos": ["Colócalo en la sala donde sospechas que está el fantasma", "Puede tardar en aparecer la escritura", "Algunos fantasmas escriben más rápido que otros", "Demonio puede escribir más rápido", "Útil para obtener evidencia de escritura", "Algunos fantasmas pueden escribir múltiples veces"]
            },
            "Linterna UV": {
                "descripcion": "Linterna ultravioleta que revela huellas dactilares invisibles y marcas dejadas por el fantasma.",
                "niveles": {
                    "Nivel 1": "Luz UV básica, alcance limitado (2 metros). Batería: 1 hora. Sin filtros. Intensidad: 365nm. Sin modos especiales.",
                    "Nivel 2": "Luz UV mejorada, mayor alcance (4 metros). Batería: 2 horas. Filtro básico. Intensidad: 365nm + 395nm. Modo estroboscópico básico.",
                    "Nivel 3": "Luz UV con filtro, mejor visibilidad (6 metros). Batería: 4 horas. Filtro avanzado. Intensidad: 365nm + 395nm + 405nm. Modo estroboscópico avanzado y múltiples frecuencias."
                },
                "uso": "Iluminar puertas, ventanas, interruptores y objetos para encontrar huellas dactilares",
                "evidencia": "Huellas dactilares revelan interacción física del fantasma",
                "consejos": ["Revisa puertas, ventanas e interruptores", "Las huellas aparecen como marcas brillantes", "Algunas huellas pueden desaparecer rápidamente", "Obake puede dejar huellas falsas", "Útil para detectar interacciones físicas", "Algunos fantasmas dejan más huellas que otros"]
            },
            "Cámara de Fotos": {
                "descripcion": "Cámara fotográfica especializada para capturar evidencia paranormal y manifestaciones del fantasma.",
                "niveles": {
                    "Nivel 1": "Cámara básica, sin flash. Resolución: 5MP. Almacenamiento: 10 fotos. Sin estabilización. Sin zoom.",
                    "Nivel 2": "Cámara con flash básico. Resolución: 8MP. Almacenamiento: 20 fotos. Estabilización básica. Zoom 2x. Modo nocturno básico.",
                    "Nivel 3": "Cámara con flash y zoom. Resolución: 12MP. Almacenamiento: 50 fotos. Estabilización avanzada. Zoom 4x. Modo nocturno avanzado y detección automática."
                },
                "uso": "Tomar fotos de actividad paranormal, fantasmas y evidencia para completar objetivos",
                "evidencia": "Fotos del fantasma, huellas, interacciones y manifestaciones",
                "consejos": ["Toma fotos de todo lo sospechoso", "Las fotos del fantasma valen más puntos", "Usa el flash para mejor iluminación", "Útil para completar objetivos", "Algunas fotos pueden revelar información oculta", "Captura manifestaciones y eventos paranormales"]
            },
            "Cámara de Video": {
                "descripcion": "Cámara de video para grabar actividad paranormal y detectar orbes y manifestaciones del fantasma.",
                "niveles": {
                    "Nivel 1": "Video básico, sin visión nocturna. Resolución: 720p. Almacenamiento: 30 minutos. Sin audio. Sin detección de movimiento.",
                    "Nivel 2": "Video con visión nocturna básica. Resolución: 1080p. Almacenamiento: 60 minutos. Audio básico. Rango nocturno: 5 metros. Detección básica de movimiento.",
                    "Nivel 3": "Video con visión nocturna y micrófono. Resolución: 4K. Almacenamiento: 120 minutos. Audio HD. Rango nocturno: 10 metros. Detección avanzada de movimiento y alertas."
                },
                "uso": "Grabar áreas para detectar orbes, manifestaciones y actividad paranormal",
                "evidencia": "Orbes, manifestaciones y actividad paranormal en video",
                "consejos": ["Coloca cámaras en áreas activas", "Los orbes son evidencia importante", "Revisa las grabaciones regularmente", "Útil para detectar actividad a distancia", "Algunos fantasmas aparecen más en video", "Captura eventos paranormales en tiempo real"]
            },
            "Proyector DOTS": {
                "descripcion": "Proyector de luz que revela la silueta del fantasma cuando pasa por delante de los haces de luz.",
                "niveles": {
                    "Nivel 1": "Proyector básico, 1 haz de luz. Rango: 2 metros. Batería: 2 horas. Sin sensores. Sin modos especiales.",
                    "Nivel 2": "Proyector mejorado, 2 haces de luz. Rango: 3 metros. Batería: 3 horas. Sensor básico de movimiento. Modo estroboscópico.",
                    "Nivel 3": "Proyector avanzado, 3 haces de luz. Rango: 4 metros. Batería: 4 horas. Sensor avanzado de movimiento. Múltiples modos y frecuencias."
                },
                "uso": "Colocar en la sala del fantasma para capturar su silueta cuando pasa por delante",
                "evidencia": "Silueta del fantasma confirma evidencia DOTS",
                "consejos": ["Colócalo en la sala del fantasma", "El fantasma debe pasar por delante", "Útil para evidencia DOTS", "Algunos fantasmas aparecen más en DOTS", "Goryo solo aparece en DOTS a través de cámara", "Captura manifestaciones visuales únicas"]
            },
            "Linterna": {
                "descripcion": "Linterna básica para iluminación en áreas oscuras durante la investigación.",
                "niveles": {
                    "Nivel 1": "Linterna básica, alcance limitado (3 metros). Batería: 2 horas. Luz blanca. Sin modos especiales.",
                    "Nivel 2": "Linterna mejorada, mayor alcance (5 metros). Batería: 4 horas. Luz ajustable. Modo estroboscópico básico.",
                    "Nivel 3": "Linterna avanzada, alcance máximo (7 metros). Batería: 6 horas. Múltiples modos de luz. Estroboscópico avanzado y SOS."
                },
                "uso": "Iluminación básica para navegar en áreas oscuras",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Útil para navegación básica", "No interfiere con investigaciones", "Algunos fantasmas reaccionan a la luz", "Útil para escape durante cazas", "No afecta evidencia paranormal", "Herramienta de supervivencia esencial"]
            },
            "Velas": {
                "descripcion": "Velas que proporcionan iluminación suave y pueden repeler temporalmente al fantasma.",
                "niveles": {
                    "Nivel 1": "Vela básica, duración 5 minutos. Radio de protección: 2 metros. Sin efectos especiales.",
                    "Nivel 2": "Vela mejorada, duración 10 minutos. Radio de protección: 3 metros. Efecto calmante básico.",
                    "Nivel 3": "Vela avanzada, duración 15 minutos. Radio de protección: 4 metros. Efecto calmante avanzado y estabilización de cordura."
                },
                "uso": "Iluminación suave y protección temporal contra el fantasma",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Protege contra ataques del fantasma", "Útil para estabilizar cordura", "Algunos fantasmas las apagan", "Útil durante cazas", "Efecto calmante en el fantasma", "Herramienta de protección temporal"]
            },
            "Crucifijo": {
                "descripcion": "Crucifijo que previene ataques del fantasma cuando está cerca.",
                "niveles": {
                    "Nivel 1": "Crucifijo básico, radio de protección: 3 metros. 2 usos. Sin efectos especiales.",
                    "Nivel 2": "Crucifijo mejorado, radio de protección: 4 metros. 3 usos. Efecto calmante básico.",
                    "Nivel 3": "Crucifijo avanzado, radio de protección: 5 metros. 4 usos. Efecto calmante avanzado y estabilización."
                },
                "uso": "Proteger contra ataques del fantasma durante cazas",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Previene ataques del fantasma", "Útil durante cazas", "Algunos fantasmas son más resistentes", "Demonio es más vulnerable", "Protección temporal", "Herramienta de supervivencia esencial"]
            },
            "Incienso": {
                "descripcion": "Incienso que puede repeler temporalmente al fantasma y proporcionar protección.",
                "niveles": {
                    "Nivel 1": "Incienso básico, duración 30 segundos. Radio de protección: 2 metros. Efecto básico.",
                    "Nivel 2": "Incienso mejorado, duración 60 segundos. Radio de protección: 3 metros. Efecto calmante.",
                    "Nivel 3": "Incienso avanzado, duración 90 segundos. Radio de protección: 4 metros. Efecto calmante avanzado y estabilización."
                },
                "uso": "Repeler temporalmente al fantasma durante cazas",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Repela temporalmente al fantasma", "Útil durante cazas", "Algunos fantasmas son más resistentes", "Efecto calmante", "Protección temporal", "Herramienta de escape"]
            },
            "Sal": {
                "descripcion": "Sal que puede crear barreras temporales contra el fantasma.",
                "niveles": {
                    "Nivel 1": "Sal básica, barrera simple. Duración: 30 segundos. Sin efectos especiales.",
                    "Nivel 2": "Sal mejorada, barrera reforzada. Duración: 60 segundos. Efecto calmante básico.",
                    "Nivel 3": "Sal avanzada, barrera máxima. Duración: 90 segundos. Efecto calmante avanzado y estabilización."
                },
                "uso": "Crear barreras temporales contra el fantasma",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Crea barreras temporales", "Útil para escape", "Algunos fantasmas pueden atravesarlas", "Protección temporal", "Herramienta de supervivencia", "Efecto variable según el fantasma"]
            },
            "Radio": {
                "descripcion": "Radio que puede atraer la atención del fantasma y facilitar la comunicación.",
                "niveles": {
                    "Nivel 1": "Radio básica, rango limitado (5 metros). Batería: 30 minutos. Sin efectos especiales.",
                    "Nivel 2": "Radio mejorada, mayor rango (7 metros). Batería: 45 minutos. Efecto de atracción básico.",
                    "Nivel 3": "Radio avanzada, rango máximo (10 metros). Batería: 60 minutos. Efecto de atracción avanzado y comunicación."
                },
                "uso": "Atraer la atención del fantasma y facilitar la comunicación",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Atrae la atención del fantasma", "Útil para SpiritBox", "Algunos fantasmas reaccionan más", "Facilita la comunicación", "Herramienta de atracción", "Efecto variable según el fantasma"]
            },
            "Detector de Movimiento": {
                "descripcion": "Sensor que detecta movimiento del fantasma y alerta de su presencia.",
                "niveles": {
                    "Nivel 1": "Sensor básico, rango 3 metros. Batería: 2 horas. Sin efectos especiales.",
                    "Nivel 2": "Sensor mejorado, rango 5 metros. Batería: 4 horas. Indicador de dirección básico.",
                    "Nivel 3": "Sensor avanzado, rango 7 metros. Batería: 6 horas. Indicador de dirección avanzado y múltiples sensores."
                },
                "uso": "Detectar movimiento del fantasma y alertar de su presencia",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Detecta movimiento del fantasma", "Útil para localizar al fantasma", "Algunos fantasmas son más activos", "Herramienta de detección", "Efecto variable según el fantasma", "Útil para estrategia"]
            },
            "Micrófono Parabólico": {
                "descripcion": "Micrófono especializado que amplifica sonidos paranormales y actividad del fantasma.",
                "niveles": {
                    "Nivel 1": "Micrófono básico, rango 5 metros. Batería: 2 horas. Sin filtros. Sin efectos especiales.",
                    "Nivel 2": "Micrófono mejorado, rango 7 metros. Batería: 4 horas. Filtro básico de ruido. Indicador de sonido.",
                    "Nivel 3": "Micrófono avanzado, rango 10 metros. Batería: 6 horas. Filtro avanzado de ruido. Múltiples frecuencias y detección automática."
                },
                "uso": "Amplificar sonidos paranormales y detectar actividad del fantasma",
                "evidencia": "No proporciona evidencia directa",
                "consejos": ["Amplifica sonidos paranormales", "Útil para detectar actividad", "Algunos fantasmas son más ruidosos", "Herramienta de detección", "Efecto variable según el fantasma", "Útil para localizar al fantasma"]
            }
        }
    
    def load_cursed_data(self):
        self.cursed_data = {
            "Ouija Board": {
                "descripcion": "Tabla Ouija que permite comunicación directa con el fantasma mediante preguntas específicas. El objeto maldito más seguro para principiantes.",
                "uso": "Hacer preguntas como '¿Dónde estás?', '¿Cuántos años tienes?', '¿Quién murió?', '¿Por qué estás aquí?'",
                "riesgo": "25% probabilidad de iniciar caza tras 3 preguntas consecutivas",
                "consumo_cordura": "-5% por pregunta realizada",
                "duracion_respuesta": "2-5 segundos por respuesta",
                "rango_comunicacion": "3 metros desde la tabla",
                "preguntas_efectivas": ["¿Dónde estás?", "¿Cuántos años tienes?", "¿Quién murió?", "¿Por qué estás aquí?", "¿Eres amigable?", "¿Cuántas personas hay aquí?"],
                "consejos": ["Ten siempre un plan de escape antes de usarla", "No uses múltiples objetos malditos simultáneamente", "El fantasma puede responder con voz distorsionada o clara", "Algunos fantasmas son más comunicativos que otros", "Útil para identificar la ubicación del fantasma", "Las respuestas pueden ser verdaderas o falsas", "El Demonio puede mentir en sus respuestas", "Ideal para principiantes por su bajo riesgo"]
            },
            "Espejo": {
                "descripcion": "Espejo que permite ver al fantasma en tiempo real y observar su comportamiento físico. Proporciona información visual directa pero con alto riesgo.",
                "uso": "Mirar al fantasma directamente para obtener información visual sobre su apariencia y comportamiento",
                "riesgo": "50% probabilidad de caza si miras más de 10 segundos consecutivos",
                "consumo_cordura": "-10% por cada uso del espejo",
                "duracion_vision": "5-15 segundos de visión del fantasma",
                "rango_deteccion": "5 metros desde el espejo",
                "informacion_visual": ["Apariencia del fantasma", "Comportamiento", "Movimientos", "Expresiones faciales", "Ropa que lleva", "Estado físico"],
                "consejos": ["No mires por más de 10 segundos consecutivos", "Ten un crucifijo cerca antes de usarlo", "El fantasma puede aparecer en el espejo y mirarte directamente", "Algunos fantasmas pueden romper el espejo", "Útil para identificar características específicas del fantasma", "El Onryo puede aparecer más claramente en el espejo", "Riesgo alto pero información valiosa", "Úsalo solo cuando estés preparado para una caza"]
            },
            "Caja de Música": {
                "descripcion": "Caja de música que atrae al fantasma cuando se reproduce, creando una conexión auditiva directa. El objeto maldito más peligroso.",
                "uso": "Reproducir música para atraer al fantasma y observar su reacción, especialmente útil para fantasmas musicales",
                "riesgo": "75% probabilidad de caza si reproduces más de 20 segundos consecutivos",
                "duracion_reproduccion": "30 segundos máximo antes de que se agote",
                "rango_atraccion": "10 metros desde la caja de música",
                "consumo_cordura": "-15% por cada uso de la caja",
                "efectos_especiales": ["El fantasma puede cantar con la música", "Puede apagar la música repentinamente", "Algunos fantasmas bailan con la música", "Puede cambiar la melodía", "Efecto hipnótico en el fantasma"],
                "consejos": ["No reproduzcas más de 20 segundos consecutivos", "Ten una ruta de escape clara antes de usarla", "El fantasma puede cantar con la música o apagarla", "Algunos fantasmas son más sensibles a la música", "El Jinn puede reaccionar más intensamente", "Útil para atraer fantasmas tímidos", "Riesgo extremadamente alto", "Úsalo solo en situaciones desesperadas"]
            },
            "Muñeco Voodoo": {
                "descripcion": "Muñeco voodoo que permite interactuar directamente con el fantasma mediante pinchazos en diferentes partes del cuerpo. Cada pinchazo provoca una reacción física específica.",
                "uso": "Pinchar diferentes partes del muñeco para provocar reacciones específicas en el fantasma",
                "riesgo": "15% probabilidad de caza por pinchazo normal, 100% si pinchas el corazón",
                "consumo_cordura": "-5% por cada pinchazo realizado",
                "usos_maximos": "10 pinchazos antes de que el muñeco se desintegre",
                "partes_cuerpo": {
                    "Cabeza": "Puede hacer que el fantasma aparezca o se manifieste",
                    "Corazón": "SIEMPRE inicia una caza inmediata",
                    "Brazos": "Puede hacer que el fantasma mueva objetos",
                    "Piernas": "Puede hacer que el fantasma camine o se mueva",
                    "Ojos": "Puede hacer que el fantasma te vea o te siga",
                    "Boca": "Puede hacer que el fantasma hable o haga ruidos"
                },
                "consejos": ["Pinchar el corazón SIEMPRE inicia una caza", "Cada pinchazo provoca una reacción física específica del fantasma", "Úsalo con extrema precaución", "Algunos fantasmas reaccionan más intensamente", "El Demonio puede ser más agresivo con los pinchazos", "Útil para provocar actividad paranormal", "Riesgo moderado pero controlable", "Ten un plan de escape antes de cada pinchazo"]
            },
            "Círculo de Invocación": {
                "descripcion": "Círculo mágico que invoca al fantasma para una confrontación directa y controlada. El objeto maldito más poderoso y peligroso.",
                "uso": "Invocar al fantasma para obtener evidencia rápidamente o para confrontación directa",
                "riesgo": "100% probabilidad de iniciar una caza inmediata",
                "consumo_cordura": "-25% por cada uso del círculo",
                "duracion_invocacion": "30 segundos de invocación activa",
                "efectos_especiales": ["El fantasma aparece en el centro del círculo", "Puede manifestarse completamente", "Puede atacar directamente", "Puede romper el círculo", "Puede escapar del círculo"],
                "consejos": ["SIEMPRE inicia una caza inmediata", "Útil solo para obtener evidencia rápidamente", "El fantasma aparece en el centro del círculo", "Algunos fantasmas pueden romper el círculo", "El Demonio puede ser más agresivo", "Úsalo solo como último recurso", "Riesgo máximo garantizado", "Ten todo el equipo de escape preparado"]
            },
            "Cartas del Tarot": {
                "descripcion": "Baraja de 22 cartas del tarot con efectos aleatorios que pueden ser beneficiosos o peligrosos. El objeto maldito más impredecible.",
                "uso": "Robar cartas para obtener efectos temporales, información o consecuencias peligrosas",
                "riesgo": "Variable según la carta robada (Death: -50% cordura, puede iniciar caza)",
                "consumo_cordura": "-5% por cada carta robada (efectos adicionales varían)",
                "total_cartas": "22 cartas únicas en la baraja",
                "tipos_cartas": {
                    "Beneficiosas (6)": ["The Sun", "The Moon", "The Star", "The World", "The Wheel of Fortune", "The Lovers"],
                    "Neutras (6)": ["The Fool", "The Magician", "The High Priestess", "The Empress", "The Emperor", "The Hierophant"],
                    "Peligrosas (10)": ["Death", "The Tower", "The Devil", "The Hanged Man", "Justice", "Strength", "The Hermit", "Temperance", "The Chariot", "Judgement"]
                },
                "efectos_especiales": {
                    "The Sun": "Cura heridas y restaura cordura completamente",
                    "The Moon": "Revela la ubicación del fantasma temporalmente",
                    "Death": "Reduce cordura en 50% y puede iniciar una caza",
                    "The Tower": "Puede hacer que el fantasma se manifieste agresivamente",
                    "The Devil": "Puede hacer que el fantasma sea más agresivo",
                    "The Star": "Protección temporal contra ataques del fantasma"
                },
                "consejos": ["Las cartas rojas son generalmente peligrosas", "Death puede iniciar una caza inmediata", "The Sun cura heridas y restaura cordura", "Usa con precaución extrema", "Algunas cartas pueden ser beneficiosas", "El riesgo es impredecible", "Útil para efectos temporales", "Ten un plan de escape antes de robar"]
            }
        }
    
    def load_locations_data(self):
        self.locations_data = {
            "Tanglewood Street House": {
                "tipo": "Residencial",
                "tamaño": "Pequeño",
                "dificultad": "Amateur",
                "descripcion": "Casa familiar ideal para principiantes con diseño simple y fácil navegación. Perfecta para aprender los fundamentos del juego.",
                "caracteristicas": ["Fácil navegación", "Pocas habitaciones", "Diseño simple", "Un piso", "Entrada principal clara", "Cocina y salón conectados"],
                "habitaciones_principales": ["Entrada", "Salón", "Cocina", "Dormitorio principal", "Baño", "Sótano"],
                "consejos": ["Perfecta para aprender los fundamentos", "Ideal para equipos pequeños (1-2 jugadores)", "Búsqueda rápida de evidencia", "Fácil escape durante cazas", "Buena para practicar con herramientas básicas", "Ideal para principiantes"]
            },
            "Ridgeview Court House": {
                "tipo": "Residencial",
                "tamaño": "Mediano",
                "dificultad": "Intermedio",
                "descripcion": "Casa de dos pisos con múltiples habitaciones y diseño más complejo. Buena transición hacia mapas más desafiantes.",
                "caracteristicas": ["Dos pisos", "Múltiples habitaciones", "Diseño complejo", "Ático", "Escaleras centrales", "Pasillos interconectados"],
                "habitaciones_principales": ["Entrada", "Salón", "Cocina", "Dormitorio 1", "Dormitorio 2", "Baño", "Ático", "Sótano"],
                "consejos": ["Buena para práctica intermedia", "Requiere trabajo en equipo", "Equilibrio entre tamaño y complejidad", "Ideal para equipos de 2-3 jugadores", "Buena para practicar estrategias", "Requiere comunicación entre pisos"]
            },
            "Bleasdale Farmhouse": {
                "tipo": "Residencial",
                "tamaño": "Grande",
                "dificultad": "Profesional",
                "descripcion": "Casa de campo grande con múltiples edificios y terreno exterior. Desafiante para equipos experimentados.",
                "caracteristicas": ["Múltiples edificios", "Terreno exterior", "Diseño complejo", "Áreas separadas", "Casa principal", "Granero", "Cobertizo"],
                "habitaciones_principales": ["Casa principal", "Granero", "Cobertizo", "Dormitorios múltiples", "Cocina grande", "Salón", "Áreas exteriores"],
                "consejos": ["Desafiante para equipos", "Requiere planificación", "Múltiples áreas de búsqueda", "Ideal para equipos de 3-4 jugadores", "Requiere coordinación entre edificios", "Buena para estrategias avanzadas"]
            },
            "Grafton Farmhouse": {
                "tipo": "Residencial",
                "tamaño": "Grande",
                "dificultad": "Profesional",
                "descripcion": "Casa de campo de dos pisos con diseño complejo y múltiples habitaciones. Requiere experiencia y estrategia.",
                "caracteristicas": ["Dos pisos", "Múltiples habitaciones", "Diseño complejo", "Sótano", "Pasillos laberínticos", "Áreas separadas"],
                "habitaciones_principales": ["Entrada", "Salón", "Cocina", "Dormitorios múltiples", "Baños", "Sótano", "Ático"],
                "consejos": ["Requiere estrategia", "Múltiples pisos para explorar", "Buena para equipos medianos", "Requiere comunicación constante", "Ideal para equipos de 3-4 jugadores", "Buena para practicar coordinación"]
            },
            "Brownstone High School": {
                "tipo": "Comercial",
                "tamaño": "Muy Grande",
                "dificultad": "Experto",
                "descripcion": "Escuela secundaria masiva con múltiples pisos y muchas habitaciones. Solo para equipos experimentados.",
                "caracteristicas": ["Múltiples pisos", "Muchas habitaciones", "Diseño laberíntico", "Pasillos largos", "Aulas múltiples", "Gimnasio", "Biblioteca"],
                "habitaciones_principales": ["Entrada principal", "Aulas múltiples", "Gimnasio", "Biblioteca", "Oficinas", "Baños", "Pasillos largos"],
                "consejos": ["Solo para equipos experimentados", "Requiere comunicación constante", "Múltiples equipos recomendados", "Ideal para equipos de 4+ jugadores", "Requiere planificación detallada", "Buena para estrategias complejas"]
            },
            "Sunny Meadows Mental Institution": {
                "tipo": "Comercial",
                "tamaño": "Masivo",
                "dificultad": "Experto",
                "descripcion": "Institución mental masiva con múltiples edificios y áreas extensas. El mapa más grande y desafiante.",
                "caracteristicas": ["Múltiples edificios", "Áreas extensas", "Diseño complejo", "Pasillos interminables", "Habitaciones múltiples", "Áreas exteriores"],
                "habitaciones_principales": ["Edificio principal", "Alas múltiples", "Habitaciones de pacientes", "Oficinas médicas", "Áreas comunes", "Patios exteriores"],
                "consejos": ["Solo para equipos muy experimentados", "Requiere múltiples equipos", "Ideal para equipos de 4+ jugadores", "Requiere planificación exhaustiva", "Buena para estrategias complejas", "El mapa más desafiante"]
            },
            "Willow Street House": {
                "tipo": "Residencial",
                "tamaño": "Pequeño",
                "dificultad": "Amateur",
                "descripcion": "Casa familiar pequeña con diseño simple. Ideal para principiantes y equipos pequeños.",
                "caracteristicas": ["Diseño simple", "Pocas habitaciones", "Un piso", "Fácil navegación", "Entrada clara"],
                "habitaciones_principales": ["Entrada", "Salón", "Cocina", "Dormitorio", "Baño"],
                "consejos": ["Ideal para principiantes", "Perfecta para equipos pequeños", "Fácil escape durante cazas", "Buena para aprender herramientas", "Navegación simple"]
            },
            "Edgefield Street House": {
                "tipo": "Residencial",
                "tamaño": "Mediano",
                "dificultad": "Intermedio",
                "descripcion": "Casa de dos pisos con diseño moderadamente complejo. Buena para equipos intermedios.",
                "caracteristicas": ["Dos pisos", "Diseño moderado", "Habitaciones interconectadas", "Escaleras", "Ático"],
                "habitaciones_principales": ["Entrada", "Salón", "Cocina", "Dormitorios", "Baños", "Ático"],
                "consejos": ["Buena para equipos intermedios", "Requiere coordinación", "Ideal para 2-3 jugadores", "Buena práctica para mapas más grandes"]
            },
            "Maple Lodge Campsite": {
                "tipo": "Exterior",
                "tamaño": "Grande",
                "dificultad": "Profesional",
                "descripcion": "Camping al aire libre con múltiples cabañas y áreas exteriores. Desafiante por el entorno exterior.",
                "caracteristicas": ["Área exterior", "Múltiples cabañas", "Terreno variado", "Áreas abiertas", "Diseño único"],
                "habitaciones_principales": ["Cabañas múltiples", "Área central", "Zonas de camping", "Áreas exteriores"],
                "consejos": ["Desafiante por el entorno exterior", "Requiere estrategias diferentes", "Ideal para equipos experimentados", "Buena para variar la experiencia"]
            },
            "Prison": {
                "tipo": "Comercial",
                "tamaño": "Muy Grande",
                "dificultad": "Experto",
                "descripcion": "Prisión masiva con múltiples celdas y áreas de seguridad. Extremadamente desafiante.",
                "caracteristicas": ["Múltiples celdas", "Pasillos largos", "Áreas de seguridad", "Diseño laberíntico", "Múltiples pisos"],
                "habitaciones_principales": ["Celdas múltiples", "Pasillos", "Áreas comunes", "Oficinas", "Patios"],
                "consejos": ["Solo para equipos muy experimentados", "Requiere múltiples equipos", "Extremadamente desafiante", "Ideal para equipos grandes"]
            },
            "Asylum": {
                "tipo": "Comercial",
                "tamaño": "Masivo",
                "dificultad": "Experto",
                "descripcion": "Manicomio masivo con múltiples edificios y áreas extensas. El mapa más desafiante disponible.",
                "caracteristicas": ["Múltiples edificios", "Áreas extensas", "Diseño complejo", "Pasillos interminables", "Habitaciones múltiples"],
                "habitaciones_principales": ["Edificios múltiples", "Habitaciones de pacientes", "Oficinas médicas", "Áreas comunes", "Patios"],
                "consejos": ["Solo para equipos muy experimentados", "Requiere múltiples equipos", "El mapa más desafiante", "Ideal para equipos grandes"]
            }
        }
    
    def load_evidence_data(self):
        self.evidence_data = {
            "EMF 5": {
                "descripcion": "Lectura de nivel 5 en el detector EMF que indica actividad paranormal definitiva. La evidencia más confiable para identificar fantasmas.",
                "herramienta": "Lector EMF",
                "significado": "Actividad paranormal definitiva y confirmada",
                "detalles_tecnicos": "Rango de detección: 3-7 metros según nivel, Frecuencia: 2-5, Batería: 1-4 horas según nivel",
                "fantasmas_especiales": ["Obake puede dejar EMF 5 falsos", "Algunos fantasmas interactúan más con objetos"],
                "consejos": ["Busca cerca de interruptores y objetos movidos", "Confirma el tipo de fantasma definitivamente", "El fantasma debe interactuar físicamente", "Útil para detectar interacciones a distancia", "Algunos fantasmas son más activos que otros", "Combínalo con otras evidencias para confirmar"]
            },
            "Temperaturas": {
                "descripcion": "Temperatura por debajo de 0°C que indica la presencia directa del fantasma. Evidencia clave para localizar al fantasma.",
                "herramienta": "Termómetro",
                "significado": "Presencia directa del fantasma en el área",
                "detalles_tecnicos": "Rango: -30°C a 70°C, Precisión: ±0.5°C a ±2°C según nivel, Tiempo de respuesta: 1-3 segundos",
                "fantasmas_especiales": ["Hantu hace que las habitaciones se enfríen más rápido", "Algunos fantasmas afectan más la temperatura"],
                "consejos": ["La sala del fantasma suele estar más fría", "Las temperaturas cambian rápidamente", "Busca habitaciones con temperatura muy baja", "Útil para identificar la ubicación del fantasma", "Combínalo con otras evidencias", "Algunos fantasmas son más fríos que otros"]
            },
            "SpiritBox": {
                "descripcion": "Respuestas del fantasma a preguntas mediante ondas de radio modificadas. Evidencia de comunicación paranormal directa.",
                "herramienta": "SpiritBox",
                "significado": "Comunicación paranormal confirmada",
                "detalles_tecnicos": "Rango: 5-10 metros según nivel, Frecuencias: 1-15, Batería: 30-60 minutos, Funciona mejor en oscuridad total",
                "fantasmas_especiales": ["Deogen hace un sonido de aliento exclusivo", "Moroi y Deogen tienen SpiritBox obligatorio"],
                "consejos": ["Funciona mejor en la oscuridad total", "Haz preguntas específicas como '¿Dónde estás?'", "Algunos fantasmas son más comunicativos", "Útil para identificar fantasmas específicos", "Combínalo con otras evidencias", "Algunos fantasmas pueden mentir en sus respuestas"]
            },
            "Escritura": {
                "descripcion": "Escritura automática o marcas que aparecen en el libro especial. Evidencia de actividad paranormal física.",
                "herramienta": "Escritura",
                "significado": "Actividad paranormal física confirmada",
                "detalles_tecnicos": "Páginas: 50-100 según nivel, Tiempo de respuesta: 1-10 minutos, Protección: básica a avanzada según nivel",
                "fantasmas_especiales": ["Demonio puede escribir más rápido", "Algunos fantasmas escriben múltiples veces"],
                "consejos": ["Colócalo en la sala del fantasma", "Puede tardar en aparecer la escritura", "Algunos fantasmas escriben más rápido", "Útil para obtener evidencia de escritura", "Combínalo con otras evidencias", "Algunos fantasmas son más activos con la escritura"]
            },
            "Ultravioleta": {
                "descripcion": "Huellas dactilares invisibles reveladas con luz ultravioleta. Evidencia de interacción física del fantasma.",
                "herramienta": "Linterna UV",
                "significado": "Interacción física del fantasma confirmada",
                "detalles_tecnicos": "Alcance: 2-6 metros según nivel, Intensidad: 365nm-405nm, Batería: 1-4 horas según nivel",
                "fantasmas_especiales": ["Obake puede dejar huellas falsas", "Algunos fantasmas dejan más huellas que otros"],
                "consejos": ["Revisa puertas, ventanas e interruptores", "Algunas desaparecen rápidamente", "Aparecen como marcas brillantes", "Útil para detectar interacciones físicas", "Combínalo con otras evidencias", "Algunos fantasmas interactúan más con objetos"]
            },
            "Orbes": {
                "descripcion": "Esferas brillantes que aparecen en grabaciones de video. Evidencia de actividad paranormal visual.",
                "herramienta": "Cámara de Video",
                "significado": "Actividad paranormal visual confirmada",
                "detalles_tecnicos": "Resolución: 720p-4K según nivel, Rango nocturno: 5-10 metros, Almacenamiento: 30-120 minutos",
                "fantasmas_especiales": ["Mimico da orbes falsos (siempre presentes)", "Algunos fantasmas aparecen más en video"],
                "consejos": ["Mantén cámaras grabando en áreas activas", "Los orbes son evidencia importante", "Revisa las grabaciones regularmente", "Útil para detectar actividad a distancia", "Combínalo con otras evidencias", "Algunos fantasmas son más visibles en video"]
            },
            "Dots": {
                "descripcion": "Silueta del fantasma que aparece cuando pasa por delante del proyector. Evidencia de manifestación visual directa.",
                "herramienta": "Proyector DOTS",
                "significado": "Manifestación visual del fantasma confirmada",
                "detalles_tecnicos": "Rango: 2-4 metros según nivel, Haces de luz: 1-3, Batería: 2-4 horas, Sensores de movimiento según nivel",
                "fantasmas_especiales": ["Goryo solo aparece en DOTS a través de cámara", "Algunos fantasmas aparecen más en DOTS"],
                "consejos": ["Colócalo en la sala del fantasma", "El fantasma debe pasar por delante", "Útil para evidencia DOTS", "Combínalo con otras evidencias", "Algunos fantasmas son más activos con DOTS", "Captura manifestaciones visuales únicas"]
            }
        }
    
    def update_ghost_list(self):
        self.ghost_listbox.delete(0, tk.END)
        for ghost_name in sorted(self.ghosts_data.keys()):
            self.ghost_listbox.insert(tk.END, ghost_name)
        self.update_ghost_evidence_status(list(self.ghosts_data.keys()))
        self.ghost_count_label.config(text="24 entidades", fg='#00ff00')
    
    def update_tool_list(self):
        self.tool_listbox.delete(0, tk.END)
        for tool_name in sorted(self.tools_data.keys()):
            self.tool_listbox.insert(tk.END, tool_name)
        self.tool_count_label.config(text="16 herramientas", fg='#00ff00')
    
    def update_cursed_list(self):
        self.cursed_listbox.delete(0, tk.END)
        for cursed_name in sorted(self.cursed_data.keys()):
            self.cursed_listbox.insert(tk.END, cursed_name)
        self.cursed_count_label.config(text="6 artefactos", fg='#00ff00')
    
    def update_location_list(self):
        self.location_listbox.delete(0, tk.END)
        for location_name in sorted(self.locations_data.keys()):
            self.location_listbox.insert(tk.END, location_name)
        self.location_count_label.config(text="11 localizaciones", fg='#00ff00')
    
    def update_evidence_list(self):
        self.evidence_listbox.delete(0, tk.END)
        for evidence_name in sorted(self.evidence_data.keys()):
            self.evidence_listbox.insert(tk.END, evidence_name)
        self.evidence_count_label.config(text="7 evidencias", fg='#00ff00')
    
    def filter_ghosts(self, *args):
        search_term = self.ghost_search_var.get().lower()
        
        # Obtener evidencias confirmadas e imposibles
        confirmed_evidences = []
        impossible_evidences = []
        for evidence, state in self.evidence_states.items():
            if state == "confirmed":
                confirmed_evidences.append(evidence)
            elif state == "impossible":
                impossible_evidences.append(evidence)
        
        self.ghost_listbox.delete(0, tk.END)
        
        matching_ghosts = []
        for ghost_name, ghost_data in self.ghosts_data.items():
            if search_term and search_term not in ghost_name.lower():
                continue
            
            # Filtrar por evidencias
            ghost_evidences = ghost_data["evidencia"]
            
            # Lógica especial para el Mimico
            if ghost_name == "Mimico":
                # Si Orbes está marcado como imposible, excluir al Mimico
                if "Orbes" in impossible_evidences:
                    continue
                
                # Para el Mimico, tratar Orbes como si siempre estuviera presente
                # pero verificar las otras evidencias normalmente
                mimico_evidences = [e for e in ghost_evidences if e != "Orbes"]
                mimico_confirmed = [e for e in confirmed_evidences if e != "Orbes"]
                mimico_impossible = [e for e in impossible_evidences if e != "Orbes"]
                
                # Verificar que tenga todas las evidencias confirmadas (excluyendo Orbes)
                if mimico_confirmed:
                    if not all(evidence in mimico_evidences for evidence in mimico_confirmed):
                        continue
                
                # Verificar que NO tenga ninguna evidencia imposible (excluyendo Orbes)
                if mimico_impossible:
                    if any(evidence in mimico_evidences for evidence in mimico_impossible):
                        continue
                
                matching_ghosts.append(ghost_name)
                self.ghost_listbox.insert(tk.END, ghost_name)
                continue
            
            # Lógica normal para todos los demás fantasmas
            # El fantasma debe tener TODAS las evidencias confirmadas
            if confirmed_evidences:
                if not all(evidence in ghost_evidences for evidence in confirmed_evidences):
                    continue
            
            # El fantasma NO debe tener NINGUNA evidencia imposible
            if impossible_evidences:
                if any(evidence in ghost_evidences for evidence in impossible_evidences):
                    continue
            
            matching_ghosts.append(ghost_name)
            self.ghost_listbox.insert(tk.END, ghost_name)
        
        self.update_ghost_evidence_status(matching_ghosts)
        
        count = len(matching_ghosts)
        if count == 1:
            self.ghost_count_label.config(text=f"{count} entidad", fg='#00ff00')
        else:
            self.ghost_count_label.config(text=f"{count} entidades", fg='#00ff00' if count > 1 else '#00ff00')
        
        if count == 0:
            self.ghost_count_label.config(text="Ninguna entidad", fg='#ff4444')
    
    def filter_tools(self, *args):
        search_term = self.tool_search_var.get().lower()
        
        self.tool_listbox.delete(0, tk.END)
        
        matching_tools = []
        for tool_name in self.tools_data.keys():
            if search_term and search_term not in tool_name.lower():
                continue
            matching_tools.append(tool_name)
            self.tool_listbox.insert(tk.END, tool_name)
        
        count = len(matching_tools)
        if count == 1:
            self.tool_count_label.config(text=f"{count} herramienta", fg='#00ff00')
        else:
            self.tool_count_label.config(text=f"{count} herramientas", fg='#00ff00' if count > 1 else '#00ff00')
        
        if count == 0:
            self.tool_count_label.config(text="Ninguna herramienta", fg='#ff4444')
    
    def filter_cursed(self, *args):
        search_term = self.cursed_search_var.get().lower()
        
        self.cursed_listbox.delete(0, tk.END)
        
        matching_cursed = []
        for cursed_name in self.cursed_data.keys():
            if search_term and search_term not in cursed_name.lower():
                continue
            matching_cursed.append(cursed_name)
            self.cursed_listbox.insert(tk.END, cursed_name)
        
        count = len(matching_cursed)
        if count == 1:
            self.cursed_count_label.config(text=f"{count} artefacto", fg='#00ff00')
        else:
            self.cursed_count_label.config(text=f"{count} artefactos", fg='#00ff00' if count > 1 else '#00ff00')
        
        if count == 0:
            self.cursed_count_label.config(text="Ningún artefacto", fg='#ff4444')
    
    def filter_locations(self, *args):
        search_term = self.location_search_var.get().lower()
        
        self.location_listbox.delete(0, tk.END)
        
        matching_locations = []
        for location_name in self.locations_data.keys():
            if search_term and search_term not in location_name.lower():
                continue
            matching_locations.append(location_name)
            self.location_listbox.insert(tk.END, location_name)
        
        count = len(matching_locations)
        if count == 1:
            self.location_count_label.config(text=f"{count} localización", fg='#00ff00')
        else:
            self.location_count_label.config(text=f"{count} localizaciones", fg='#00ff00' if count > 1 else '#00ff00')
        
        if count == 0:
            self.location_count_label.config(text="Ninguna localización", fg='#ff4444')
    
    def filter_evidence(self, *args):
        search_term = self.evidence_search_var.get().lower()
        
        self.evidence_listbox.delete(0, tk.END)
        
        matching_evidence = []
        for evidence_name in self.evidence_data.keys():
            if search_term and search_term not in evidence_name.lower():
                continue
            matching_evidence.append(evidence_name)
            self.evidence_listbox.insert(tk.END, evidence_name)
        
        count = len(matching_evidence)
        if count == 1:
            self.evidence_count_label.config(text=f"{count} evidencia", fg='#00ff00')
        else:
            self.evidence_count_label.config(text=f"{count} evidencias", fg='#00ff00' if count > 1 else '#00ff00')
        
        if count == 0:
            self.evidence_count_label.config(text="Ninguna evidencia", fg='#ff4444')
    
    def update_ghost_evidence_status(self, matching_ghosts):
        """Actualiza el estado visual de los botones de evidencias basado en los fantasmas que coinciden"""
        evidence_counts = {}
        for evidence in self.evidence_states.keys():
            evidence_counts[evidence] = 0
        
        for ghost_name in matching_ghosts:
            ghost_data = self.ghosts_data[ghost_name]
            for evidence in ghost_data['evidencia']:
                if evidence in evidence_counts:
                    evidence_counts[evidence] += 1
            
            # Lógica especial para el Mimico: siempre cuenta para orbes
            if ghost_name == "Mimico" and "Orbes" in evidence_counts:
                evidence_counts["Orbes"] += 1
        
        for evidence, count in evidence_counts.items():
            btn = self.ghost_evidence_checkbuttons[evidence]['btn']
            state = self.evidence_states[evidence]
            
            # Actualizar el texto del botón con el nuevo contador
            current_text = btn.cget("text")
            lines = current_text.split('\n')
            evidence_name = lines[0]
            
            # Remover símbolos de estado si existen
            if evidence_name.startswith("✓ "):
                evidence_name = evidence_name[2:]
            elif evidence_name.startswith("✗ "):
                evidence_name = evidence_name[2:]
            
            # Construir el nuevo texto del botón
            if state == "confirmed":
                new_text = f"✓ {evidence_name}\n({count})"
            elif state == "impossible":
                new_text = f"✗ {evidence_name}\n({count})"
            else:  # possible
                new_text = f"{evidence_name}\n({count})"
            
            # Aplicar atenuación visual si el contador es cero
            if count == 0:
                # Colores atenuados para evidencias sin posibilidades
                if state == "confirmed":
                    btn.config(text=new_text, bg='#0d2d0d', fg='#666666')  # Verde muy oscuro con texto gris
                elif state == "impossible":
                    btn.config(text=new_text, bg='#2d0d0d', fg='#666666')  # Rojo muy oscuro con texto gris
                else:  # possible
                    btn.config(text=new_text, bg='#0d0d0d', fg='#666666')  # Gris muy oscuro con texto gris
            else:
                # Colores normales para evidencias con posibilidades
                if state == "confirmed":
                    btn.config(text=new_text, bg='#1a4d1a', fg='#00ff00')
                elif state == "impossible":
                    btn.config(text=new_text, bg='#4d1a1a', fg='#ff4444')
                else:  # possible
                    btn.config(text=new_text, bg='#1a1a1a', fg='#e0e0e0')
    
    def clear_ghost_filters(self):
        self.ghost_search_var.set('')
        # Resetear todos los estados de evidencias a "possible"
        for evidence in self.evidence_states.keys():
            self.evidence_states[evidence] = "possible"
            self.update_evidence_button_appearance(evidence)
        self.update_ghost_list()
        self.update_ghost_evidence_status(list(self.ghosts_data.keys()))
    
    def show_ghost_details(self, event):
        selection = self.ghost_listbox.curselection()
        if not selection:
            return
        
        ghost_name = self.ghost_listbox.get(selection[0])
        ghost_data = self.ghosts_data[ghost_name]
        
        self.ghost_details_text.delete(1.0, tk.END)
        
        # Encabezado principal
        details = f"👻 {ghost_name.upper()}\n"
        details += "═" * 60 + "\n\n"
        
        # Información básica en formato compacto
        details += "📋 INFORMACIÓN BÁSICA\n"
        details += "─" * 30 + "\n"
        details += f"📝 Descripción: {ghost_data['descripcion']}\n"
        details += f"🏃 Velocidad: {ghost_data['velocidad']}\n"
        details += f"🚪 Paredes: {ghost_data['parapedos']}\n"
        details += f"🧠 Cordura para atacar: {ghost_data['cordura_ataque']}\n\n"
        
        # Evidencias con formato mejorado
        details += "🔍 EVIDENCIAS REQUERIDAS\n"
        details += "─" * 30 + "\n"
        for evidence in ghost_data['evidencia']:
            is_obligatory = self.is_evidence_obligatory(ghost_name, evidence)
            is_false_evidence = self.is_false_evidence(ghost_name, evidence)
            evidence_icon = self.get_evidence_icon(evidence)
            
            if is_false_evidence:
                details += f"   {evidence_icon} {evidence} (FALSO Y OBLIGATORIO)\n"
            elif is_obligatory:
                details += f"   {evidence_icon} {evidence} (OBLIGATORIA)\n"
            else:
                details += f"   {evidence_icon} {evidence}\n"
        details += "\n"
        
        # Habilidades especiales
        details += "⚡ HABILIDADES ESPECIALES\n"
        details += "─" * 30 + "\n"
        for ability in ghost_data['habilidades']:
            details += f"   ⚡ {ability}\n"
        details += "\n"
        
        # Consejos estratégicos
        details += "💡 CONSEJOS ESTRATÉGICOS\n"
        details += "─" * 30 + "\n"
        for i, tip in enumerate(ghost_data['consejos'], 1):
            details += f"   {i}. {tip}\n"
        
        self.ghost_details_text.insert(1.0, details)
    
    def show_tool_details(self, event):
        selection = self.tool_listbox.curselection()
        if not selection:
            return
        
        tool_name = self.tool_listbox.get(selection[0])
        tool_data = self.tools_data[tool_name]
        
        self.tool_details_text.delete(1.0, tk.END)
        
        details = f"🔧 {tool_name}\n"
        details += "═" * 50 + "\n\n"
        
        details += "📋 DESCRIPCIÓN:\n"
        details += f"   {tool_data['descripcion']}\n\n"
        
        details += "📊 NIVELES:\n"
        for level, description in tool_data['niveles'].items():
            details += f"   • {level}: {description}\n"
        details += "\n"
        
        details += "🎯 USO:\n"
        details += f"   • {tool_data['uso']}\n\n"
        
        details += "🔍 EVIDENCIA:\n"
        details += f"   • {tool_data['evidencia']}\n\n"
        
        details += "💡 CONSEJOS:\n"
        for tip in tool_data['consejos']:
            details += f"   • {tip}\n"
        
        self.tool_details_text.insert(1.0, details)
    
    def show_cursed_details(self, event):
        selection = self.cursed_listbox.curselection()
        if not selection:
            return
        
        cursed_name = self.cursed_listbox.get(selection[0])
        cursed_data = self.cursed_data[cursed_name]
        
        self.cursed_details_text.delete(1.0, tk.END)
        
        details = f"💀 {cursed_name}\n"
        details += "═" * 50 + "\n\n"
        
        details += "📋 DESCRIPCIÓN:\n"
        details += f"   {cursed_data['descripcion']}\n\n"
        
        details += "🎯 USO:\n"
        details += f"   • {cursed_data['uso']}\n\n"
        
        details += "⚠️ RIESGO:\n"
        details += f"   • {cursed_data['riesgo']}\n\n"
        
        details += "🧠 CONSUMO DE CORDURA:\n"
        details += f"   • {cursed_data['consumo_cordura']}\n\n"
        
        details += "💡 CONSEJOS:\n"
        for tip in cursed_data['consejos']:
            details += f"   • {tip}\n"
        
        # Agregar información adicional si existe
        if 'duracion_respuesta' in cursed_data:
            details += f"\n⏱️ DURACIÓN DE RESPUESTA:\n   • {cursed_data['duracion_respuesta']}\n"
        if 'rango_comunicacion' in cursed_data:
            details += f"\n📡 RANGO DE COMUNICACIÓN:\n   • {cursed_data['rango_comunicacion']}\n"
        if 'duracion_vision' in cursed_data:
            details += f"\n👁️ DURACIÓN DE VISIÓN:\n   • {cursed_data['duracion_vision']}\n"
        if 'rango_deteccion' in cursed_data:
            details += f"\n📡 RANGO DE DETECCIÓN:\n   • {cursed_data['rango_deteccion']}\n"
        if 'duracion_reproduccion' in cursed_data:
            details += f"\n🎵 DURACIÓN DE REPRODUCCIÓN:\n   • {cursed_data['duracion_reproduccion']}\n"
        if 'rango_atraccion' in cursed_data:
            details += f"\n🎯 RANGO DE ATRACCIÓN:\n   • {cursed_data['rango_atraccion']}\n"
        if 'usos_maximos' in cursed_data:
            details += f"\n🔢 USOS MÁXIMOS:\n   • {cursed_data['usos_maximos']}\n"
        if 'duracion_invocacion' in cursed_data:
            details += f"\n⏱️ DURACIÓN DE INVOCACIÓN:\n   • {cursed_data['duracion_invocacion']}\n"
        if 'total_cartas' in cursed_data:
            details += f"\n🃏 TOTAL DE CARTAS:\n   • {cursed_data['total_cartas']}\n"
        if 'tipos_cartas' in cursed_data:
            details += f"\n📊 TIPOS DE CARTAS:\n   • {cursed_data['tipos_cartas']}\n"
        
        self.cursed_details_text.insert(1.0, details)
    
    def show_location_details(self, event):
        selection = self.location_listbox.curselection()
        if not selection:
            return
        
        location_name = self.location_listbox.get(selection[0])
        location_data = self.locations_data[location_name]
        
        self.location_details_text.delete(1.0, tk.END)
        
        details = f"🏠 {location_name}\n"
        details += "═" * 50 + "\n\n"
        
        details += "📋 DESCRIPCIÓN:\n"
        details += f"   {location_data['descripcion']}\n\n"
        
        details += "🏷️ TIPO:\n"
        details += f"   • {location_data['tipo']}\n\n"
        
        details += "📏 TAMAÑO:\n"
        details += f"   • {location_data['tamaño']}\n\n"
        
        details += "🎯 DIFICULTAD:\n"
        details += f"   • {location_data['dificultad']}\n\n"
        
        details += "🏗️ CARACTERÍSTICAS:\n"
        for char in location_data['caracteristicas']:
            details += f"   • {char}\n"
        details += "\n"
        
        details += "💡 CONSEJOS:\n"
        for tip in location_data['consejos']:
            details += f"   • {tip}\n"
        
        self.location_details_text.insert(1.0, details)
    
    def show_evidence_details(self, event):
        selection = self.evidence_listbox.curselection()
        if not selection:
            return
        
        evidence_name = self.evidence_listbox.get(selection[0])
        evidence_data = self.evidence_data[evidence_name]
        
        self.evidence_details_text.delete(1.0, tk.END)
        
        details = f"📸 {evidence_name}\n"
        details += "═" * 50 + "\n\n"
        
        details += "📋 DESCRIPCIÓN:\n"
        details += f"   {evidence_data['descripcion']}\n\n"
        
        details += "🔧 HERRAMIENTA:\n"
        details += f"   • {evidence_data['herramienta']}\n\n"
        
        details += "🎯 SIGNIFICADO:\n"
        details += f"   • {evidence_data['significado']}\n\n"
        
        details += "🔧 DETALLES TÉCNICOS:\n"
        details += f"   • {evidence_data['detalles_tecnicos']}\n\n"
        
        details += "💡 CONSEJOS:\n"
        for tip in evidence_data['consejos']:
            details += f"   • {tip}\n"
        
        self.evidence_details_text.insert(1.0, details)

def main():
    root = tk.Tk()
    app = PhasmophobiaGuide(root)
    root.mainloop()

if __name__ == "__main__":
    main()
