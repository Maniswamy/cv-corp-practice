class University:
    name="Mallareddy"
    @classmethod
    def show_name(cls):
class College(University):
        print(cls.name) 
    pass
College.show_name()