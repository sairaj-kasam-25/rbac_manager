import json

class DataLayer:
    def __init__(self, db_connection=None):
        """
        Initialize the DataLayer with an optional database connection.
        If no database connection is provided, it will default to reading from JSON files.
        """
        self.db_connection = db_connection

    def fetch_from_db(self, query):
        """
        Fetch data from the database using the provided query.
        This is a placeholder for actual database logic.
        """
        if not self.db_connection:
            raise ValueError("Database connection is not configured.")

        # Example: Execute the query and fetch results
        cursor = self.db_connection.cursor()
        cursor.execute(query)
        return cursor.fetchall()

    def load_json(self, file_path):
        """
        Load JSON data from a file.
        """
        with open(file_path, 'r') as file:
            return json.load(file)

    def get_role_mappings(self, role_name, source="json", file_path=None):
        """
        Retrieve role mappings for a given role name from the specified source (DB or JSON).
        """
        if source == "db":
            query = f"SELECT * FROM role_mappings WHERE role = '{role_name}'"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            role_mappings = self.load_json(file_path)
            for mapping in role_mappings.get("mappings", []):
                if mapping.get("role") == role_name:
                    return mapping
        return {}

    def get_api_permission_groups(self, source="json", file_path=None):
        """
        Retrieve API permission groups from the specified source (DB or JSON).
        """
        if source == "db":
            query = "SELECT * FROM api_permission_groups"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            return self.load_json(file_path)
        return {}

    def get_api_routes(self, source="json", file_path=None):
        """
        Retrieve API routes from the specified source (DB or JSON).
        """
        if source == "db":
            query = "SELECT * FROM api_routes"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            return self.load_json(file_path)
        return {}

    def get_modules(self, source="json", file_path=None):
        """
        Retrieve modules from the specified source (DB or JSON).
        """
        if source == "db":
            query = "SELECT * FROM modules"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            return self.load_json(file_path)
        return {}

    def get_ui_permission_groups(self, source="json", file_path=None):
        """
        Retrieve UI permission groups from the specified source (DB or JSON).
        """
        if source == "db":
            query = "SELECT * FROM ui_permission_groups"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            return self.load_json(file_path)
        return {}

    def get_ui_routes(self, source="json", file_path=None):
        """
        Retrieve UI routes from the specified source (DB or JSON).
        """
        if source == "db":
            query = "SELECT * FROM ui_routes"
            return self.fetch_from_db(query)
        elif source == "json" and file_path:
            return self.load_json(file_path)
        return {}
