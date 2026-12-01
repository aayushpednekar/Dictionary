class company:
    def get_company_name(self):
        print("in parent class")
        return "Google"

class employee(company):
    def info(self):
        company_name = super().get_company_name()
        print("pratham works at", company_name)

empl = employee()
empl.info()