import customtkinter as ctk
from tkinter import ttk
from CTkMessagebox import CTkMessagebox

from services.resource_service import ResourceService


class ResourceFrame(ctk.CTkFrame):

    def __init__(self, master, user=None):
        super().__init__(
            master,
            fg_color="#F5F7FA"
        )

        self.user = user
        self.service = ResourceService()

        self.all_resources = []
        self.campus_map = {}

        self.build_interface()
        self.load_campuses()
        self.load_resources()

    # ============================================================
    # MAIN INTERFACE
    # ============================================================

    def build_interface(self):

        # --------------------------------------------------------
        # HEADER
        # --------------------------------------------------------

        header = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=0,
            height=90
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        title_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_frame.pack(
            side="left",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            title_frame,
            text="Resources",
            font=("Arial", 26, "bold"),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Manage campus resources and availability",
            font=("Arial", 13),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        # --------------------------------------------------------
        # CONTENT
        # --------------------------------------------------------

        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )

        # --------------------------------------------------------
        # STATISTICS
        # --------------------------------------------------------

        stats_frame = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        self.total_card = self.create_stat_card(
            stats_frame,
            "Total Resources",
            "0"
        )

        self.total_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.available_card = self.create_stat_card(
            stats_frame,
            "Available",
            "0"
        )

        self.available_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.booked_card = self.create_stat_card(
            stats_frame,
            "Booked",
            "0"
        )

        self.booked_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )

        self.selected_card = self.create_stat_card(
            stats_frame,
            "Selected",
            "0"
        )

        self.selected_card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(10, 0)
        )

        # --------------------------------------------------------
        # TOOLBAR
        # --------------------------------------------------------

        toolbar = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        toolbar.pack(
            fill="x",
            pady=(0, 15)
        )

        # Search
        search_frame = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )

        search_frame.pack(
            side="left",
            padx=15,
            pady=15
        )

        ctk.CTkLabel(
            search_frame,
            text="Search",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.search_entry = ctk.CTkEntry(
            search_frame,
            width=250,
            height=38,
            placeholder_text="Search resources..."
        )

        self.search_entry.pack()

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_resources
        )

        # Campus filter
        filter_frame = ctk.CTkFrame(
            toolbar,
            fg_color="transparent"
        )

        filter_frame.pack(
            side="left",
            padx=10,
            pady=15
        )

        ctk.CTkLabel(
            filter_frame,
            text="Campus",
            font=("Arial", 12, "bold"),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        self.campus_filter = ctk.CTkComboBox(
            filter_frame,
            width=180,
            height=38,
            values=["All Campuses"],
            command=self.filter_by_campus
        )

        self.campus_filter.set(
            "All Campuses"
        )

        self.campus_filter.pack()

        # Refresh
        ctk.CTkButton(
            toolbar,
            text="⟳  Refresh",
            width=110,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 12, "bold"),
            command=self.load_resources
        ).pack(
            side="left",
            padx=10,
            pady=15
        )

        # Add
        ctk.CTkButton(
            toolbar,
            text="+  Add Resource",
            width=140,
            height=38,
            corner_radius=8,
            fg_color="#16A34A",
            hover_color="#15803D",
            font=("Arial", 12, "bold"),
            command=self.open_add_dialog
        ).pack(
            side="right",
            padx=(5, 15),
            pady=15
        )

        # Edit
        ctk.CTkButton(
            toolbar,
            text="Edit",
            width=90,
            height=38,
            corner_radius=8,
            fg_color="#F59E0B",
            hover_color="#D97706",
            font=("Arial", 12, "bold"),
            command=self.edit_selected_resource
        ).pack(
            side="right",
            padx=5,
            pady=15
        )

        # Delete
        ctk.CTkButton(
            toolbar,
            text="Delete",
            width=90,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=("Arial", 12, "bold"),
            command=self.delete_selected_resource
        ).pack(
            side="right",
            padx=5,
            pady=15
        )

        # --------------------------------------------------------
        # TABLE CONTAINER
        # --------------------------------------------------------

        table_container = ctk.CTkFrame(
            content,
            fg_color="white",
            corner_radius=12
        )

        table_container.pack(
            fill="both",
            expand=True
        )

        table_header = ctk.CTkFrame(
            table_container,
            fg_color="transparent",
            height=55
        )

        table_header.pack(
            fill="x",
            padx=20,
            pady=(10, 0)
        )

        table_header.pack_propagate(False)

        ctk.CTkLabel(
            table_header,
            text="Resource List",
            font=("Arial", 17, "bold"),
            text_color="#1F2937"
        ).pack(
            side="left",
            pady=10
        )

        ctk.CTkLabel(
            table_header,
            text="Double-click a resource to edit",
            font=("Arial", 11),
            text_color="#9CA3AF"
        ).pack(
            side="right",
            pady=10
        )

        # --------------------------------------------------------
        # TREEVIEW STYLE
        # --------------------------------------------------------

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Treeview",
            background="white",
            foreground="#374151",
            rowheight=42,
            fieldbackground="white",
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#F3F4F6",
            foreground="#374151",
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=8
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#DBEAFE")
            ],
            foreground=[
                ("selected", "#1E3A8A")
            ]
        )

        # --------------------------------------------------------
        # TABLE
        # --------------------------------------------------------

        table_frame = ctk.CTkFrame(
            table_container,
            fg_color="transparent"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        columns = (
            "ID",
            "Campus",
            "Name",
            "Type",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = {
            "ID": 70,
            "Campus": 180,
            "Name": 220,
            "Type": 180,
            "Status": 140
        }

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=widths[column],
                minwidth=70,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.bind(
            "<Double-1>",
            lambda event: self.edit_selected_resource()
        )

        self.table.bind(
            "<<TreeviewSelect>>",
            self.update_selected_count
        )

    # ============================================================
    # STAT CARD
    # ============================================================

    def create_stat_card(
        self,
        parent,
        title,
        value
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=12,
            height=85
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 11),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            padx=18,
            pady=(13, 0)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 22, "bold"),
            text_color="#111827"
        )

        value_label.pack(
            anchor="w",
            padx=18,
            pady=(2, 8)
        )

        card.value_label = value_label

        return card

    # ============================================================
    # CAMPUSES
    # ============================================================

    def load_campuses(self):

        try:

            campuses = self.service.get_campuses()

            self.campus_map = {
                name: campus_id
                for campus_id, name in campuses
            }

            names = list(
                self.campus_map.keys()
            )

            self.campus_filter.configure(
                values=["All Campuses"] + names
            )

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=f"Unable to load campuses.\n\n{e}",
                icon="cancel"
            )

    # ============================================================
    # LOAD RESOURCES
    # ============================================================

    def load_resources(self):

        try:

            self.all_resources = (
                self.service.get_all_resources()
            )

            self.display_resources(
                self.all_resources
            )

            self.update_statistics()

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=f"Unable to load resources.\n\n{e}",
                icon="cancel"
            )

    # ============================================================
    # DISPLAY
    # ============================================================

    def display_resources(
        self,
        resources
    ):

        for item in self.table.get_children():
            self.table.delete(item)

        for resource in resources:

            item = self.table.insert(
                "",
                "end",
                values=resource
            )

            status = str(
                resource[4]
            ).lower()

            if status == "available":

                self.table.item(
                    item,
                    tags=("available",)
                )

            elif status == "booked":

                self.table.item(
                    item,
                    tags=("booked",)
                )

            elif status == "maintenance":

                self.table.item(
                    item,
                    tags=("maintenance",)
                )

            elif status == "inactive":

                self.table.item(
                    item,
                    tags=("inactive",)
                )

        self.table.tag_configure(
            "available",
            foreground="#15803D"
        )

        self.table.tag_configure(
            "booked",
            foreground="#B45309"
        )

        self.table.tag_configure(
            "maintenance",
            foreground="#7C3AED"
        )

        self.table.tag_configure(
            "inactive",
            foreground="#6B7280"
        )

    # ============================================================
    # SEARCH
    # ============================================================

    def search_resources(
        self,
        event=None
    ):

        keyword = (
            self.search_entry
            .get()
            .strip()
        )

        if not keyword:

            self.display_resources(
                self.all_resources
            )

            return

        try:

            results = (
                self.service.search_resources(
                    keyword
                )
            )

            self.display_resources(
                results
            )

        except Exception as e:

            CTkMessagebox(
                title="Search Error",
                message=f"Unable to search resources.\n\n{e}",
                icon="cancel"
            )

    # ============================================================
    # CAMPUS FILTER
    # ============================================================

    def filter_by_campus(
        self,
        selected
    ):

        if selected == "All Campuses":

            self.display_resources(
                self.all_resources
            )

            return

        filtered = [
            resource
            for resource in self.all_resources
            if str(resource[1]) == str(selected)
        ]

        self.display_resources(
            filtered
        )

    # ============================================================
    # STATISTICS
    # ============================================================

    def update_statistics(self):

        try:

            total = self.service.total_resources()
            available = self.service.available_resources()
            booked = self.service.booked_resources()

            self.total_card.value_label.configure(
                text=str(total)
            )

            self.available_card.value_label.configure(
                text=str(available)
            )

            self.booked_card.value_label.configure(
                text=str(booked)
            )

        except Exception:
            pass

    # ============================================================
    # SELECTED
    # ============================================================

    def update_selected_count(
        self,
        event=None
    ):

        count = len(
            self.table.selection()
        )

        self.selected_card.value_label.configure(
            text=str(count)
        )

    # ============================================================
    # ADD RESOURCE
    # ============================================================

    def open_add_dialog(self):

        window = ctk.CTkToplevel(
            self
        )

        window.title(
            "Add Resource"
        )

        window.geometry(
            "500x500"
        )

        window.resizable(
            False,
            False
        )

        window.transient(
            self
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Add New Resource",
            font=("Arial", 24, "bold"),
            text_color="#1F2937"
        ).pack(
            pady=(30, 5)
        )

        ctk.CTkLabel(
            window,
            text="Add a resource to a campus",
            font=("Arial", 12),
            text_color="#6B7280"
        ).pack(
            pady=(0, 25)
        )

        # Campus
        ctk.CTkLabel(
            window,
            text="Campus",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        campus_names = list(
            self.campus_map.keys()
        )

        campus_menu = ctk.CTkComboBox(
            window,
            width=420,
            height=40,
            values=campus_names
        )

        campus_menu.pack(
            padx=40,
            pady=(5, 15)
        )

        if campus_names:
            campus_menu.set(
                campus_names[0]
            )

        # Name
        ctk.CTkLabel(
            window,
            text="Resource Name",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        name_entry = ctk.CTkEntry(
            window,
            width=420,
            height=40,
            placeholder_text="e.g. Computer Lab 1"
        )

        name_entry.pack(
            padx=40,
            pady=(5, 15)
        )

        # Type
        ctk.CTkLabel(
            window,
            text="Resource Type",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        type_entry = ctk.CTkEntry(
            window,
            width=420,
            height=40,
            placeholder_text="e.g. Laboratory"
        )

        type_entry.pack(
            padx=40,
            pady=(5, 25)
        )

        def save():

            campus_name = (
                campus_menu.get().strip()
            )

            name = (
                name_entry.get().strip()
            )

            resource_type = (
                type_entry.get().strip()
            )

            if not campus_name:

                CTkMessagebox(
                    title="Missing Information",
                    message="Please select a campus.",
                    icon="warning"
                )

                return

            if not name:

                CTkMessagebox(
                    title="Missing Information",
                    message="Please enter a resource name.",
                    icon="warning"
                )

                return

            if not resource_type:

                CTkMessagebox(
                    title="Missing Information",
                    message="Please enter the resource type.",
                    icon="warning"
                )

                return

            try:

                campus_id = self.campus_map[
                    campus_name
                ]

                self.service.add_resource(
                    campus_id,
                    name,
                    resource_type
                )

                window.destroy()

                self.load_resources()

                CTkMessagebox(
                    title="Success",
                    message="Resource added successfully.",
                    icon="check"
                )

            except Exception as e:

                CTkMessagebox(
                    title="Error",
                    message=f"Unable to add resource.\n\n{e}",
                    icon="cancel"
                )

        ctk.CTkButton(
            window,
            text="Add Resource",
            width=200,
            height=42,
            corner_radius=8,
            fg_color="#16A34A",
            hover_color="#15803D",
            font=("Arial", 12, "bold"),
            command=save
        ).pack()

    # ============================================================
    # EDIT RESOURCE
    # ============================================================

    def edit_selected_resource(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message="Please select a resource.",
                icon="warning"
            )

            return

        values = self.table.item(
            selected[0],
            "values"
        )

        resource_id = values[0]

        self.open_edit_dialog(
            resource_id
        )

    def open_edit_dialog(
        self,
        resource_id
    ):

        try:

            resource = (
                self.service.get_resource(
                    resource_id
                )
            )

            campuses = (
                self.service.get_campuses()
            )

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=f"Unable to load resource.\n\n{e}",
                icon="cancel"
            )

            return

        if not resource:

            CTkMessagebox(
                title="Not Found",
                message="Resource could not be found.",
                icon="warning"
            )

            return

        window = ctk.CTkToplevel(
            self
        )

        window.title(
            "Edit Resource"
        )

        window.geometry(
            "500x560"
        )

        window.resizable(
            False,
            False
        )

        window.transient(
            self
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Edit Resource",
            font=("Arial", 24, "bold"),
            text_color="#1F2937"
        ).pack(
            pady=(30, 5)
        )

        ctk.CTkLabel(
            window,
            text=f"Resource ID: {resource_id}",
            font=("Arial", 12),
            text_color="#6B7280"
        ).pack(
            pady=(0, 25)
        )

        # Campus
        ctk.CTkLabel(
            window,
            text="Campus",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        campus_names = [
            campus[1]
            for campus in campuses
        ]

        campus_menu = ctk.CTkComboBox(
            window,
            width=420,
            height=40,
            values=campus_names
        )

        campus_menu.pack(
            padx=40,
            pady=(5, 15)
        )

        for campus in campuses:

            if campus[0] == resource[1]:

                campus_menu.set(
                    campus[1]
                )

                break

        # Name
        ctk.CTkLabel(
            window,
            text="Resource Name",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        name_entry = ctk.CTkEntry(
            window,
            width=420,
            height=40
        )

        name_entry.insert(
            0,
            resource[2]
        )

        name_entry.pack(
            padx=40,
            pady=(5, 15)
        )

        # Type
        ctk.CTkLabel(
            window,
            text="Resource Type",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        type_entry = ctk.CTkEntry(
            window,
            width=420,
            height=40
        )

        type_entry.insert(
            0,
            resource[3]
        )

        type_entry.pack(
            padx=40,
            pady=(5, 15)
        )

        # Status
        ctk.CTkLabel(
            window,
            text="Status",
            font=("Arial", 12, "bold")
        ).pack(
            anchor="w",
            padx=40
        )

        status_menu = ctk.CTkComboBox(
            window,
            width=420,
            height=40,
            values=[
                "Available",
                "Booked",
                "Maintenance",
                "Inactive"
            ]
        )

        status_menu.set(
            resource[4]
        )

        status_menu.pack(
            padx=40,
            pady=(5, 25)
        )

        def save():

            campus_name = (
                campus_menu.get().strip()
            )

            name = (
                name_entry.get().strip()
            )

            resource_type = (
                type_entry.get().strip()
            )

            status = (
                status_menu.get().strip()
            )

            campus_id = None

            for campus in campuses:

                if campus[1] == campus_name:

                    campus_id = campus[0]

                    break

            if campus_id is None:

                CTkMessagebox(
                    title="Error",
                    message="Please select a valid campus.",
                    icon="warning"
                )

                return

            if not name:

                CTkMessagebox(
                    title="Missing Information",
                    message="Resource name cannot be empty.",
                    icon="warning"
                )

                return

            if not resource_type:

                CTkMessagebox(
                    title="Missing Information",
                    message="Resource type cannot be empty.",
                    icon="warning"
                )

                return

            try:

                self.service.update_resource(
                    resource_id,
                    campus_id,
                    name,
                    resource_type,
                    status
                )

                window.destroy()

                self.load_resources()

                CTkMessagebox(
                    title="Success",
                    message="Resource updated successfully.",
                    icon="check"
                )

            except Exception as e:

                CTkMessagebox(
                    title="Error",
                    message=f"Unable to update resource.\n\n{e}",
                    icon="cancel"
                )

        ctk.CTkButton(
            window,
            text="Save Changes",
            width=200,
            height=42,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 12, "bold"),
            command=save
        ).pack()

    # ============================================================
    # DELETE RESOURCE
    # ============================================================

    def delete_selected_resource(self):

        selected = self.table.selection()

        if not selected:

            CTkMessagebox(
                title="No Selection",
                message="Please select a resource to delete.",
                icon="warning"
            )

            return

        values = self.table.item(
            selected[0],
            "values"
        )

        resource_id = values[0]
        resource_name = values[2]
        status = str(values[4])

        if status.lower() == "booked":

            CTkMessagebox(
                title="Not Allowed",
                message=(
                    "This resource is currently booked "
                    "and cannot be deleted."
                ),
                icon="warning"
            )

            return

        answer = CTkMessagebox(
            title="Delete Resource",
            message=(
                f"Are you sure you want to delete "
                f"'{resource_name}'?"
            ),
            icon="question",
            option_1="Cancel",
            option_2="Delete"
        )

        if answer.get() != "Delete":
            return

        try:

            self.service.delete_resource(
                resource_id
            )

            self.load_resources()

            CTkMessagebox(
                title="Success",
                message="Resource deleted successfully.",
                icon="check"
            )

        except Exception as e:

            CTkMessagebox(
                title="Error",
                message=(
                    "Unable to delete the resource.\n\n"
                    f"{e}"
                ),
                icon="cancel"
            )