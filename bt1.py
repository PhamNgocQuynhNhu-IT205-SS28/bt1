from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_id, fullname):
        self.employee_id = employee_id
        self.fullname = fullname
        self.__working_hours = 0

    @property
    def fullname(self):
        return self.__fullname

    @fullname.setter
    def fullname(self, value):
        self.__fullname = " ".join(value.split()).upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    @staticmethod
    def validate_employee_code(emp_code):
        if not emp_code.startswith("RKE") or len(emp_code) != 10:
            raise ValueError(
                "Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
            )

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours


class Lecturer(BaseEmployee):
    def __init__(self, employee_id, fullname):
        super().__init__(employee_id, fullname)
        self.teaching_slots = 0
        self.kpi = 0

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, employee_id, fullname, kpi_target=100000000):
        super().__init__(employee_id, fullname)
        self.kpi_target = kpi_target
        self.revenue_generated = 0

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_id, fullname):
        Lecturer.__init__(self, employee_id, fullname)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.employee_id}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.employee_id}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật"
        )


employees = []
current_employee = None

while True:
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & Kiểm tra MRO")
    print("3. Ghi nhận công nhật & Cập nhật KPI")
    print("4. Tổng hợp quỹ lương")
    print("5. Kiểm tra Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát chương trình")
    print("=============================================")

    choice = input("Chọn chức năng (1-7): ")

    match choice:
        case "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer")
            print("2. Admission Staff")
            print("3. Hybrid Manager")

            type_choice = input("Chọn loại nhân sự: ")
            employee_id = input("Nhập mã nhân sự: ")
            fullname = input("Nhập họ tên: ")

            try:
                BaseEmployee.validate_employee_code(employee_id)

                if type_choice == "1":
                    emp = Lecturer(employee_id, fullname)

                elif type_choice == "2":
                    emp = AdmissionStaff(employee_id, fullname)

                elif type_choice == "3":
                    emp = HybridManager(employee_id, fullname)

                else:
                    print("Loại nhân sự không hợp lệ")
                    continue

                employees.append(emp)
                current_employee = emp

                print("Tuyển dụng thành công!")
                print("Tên nhân sự:", emp.fullname)

            except ValueError as e:
                print(e)

        case "2":
            if current_employee is None:
                print("Chưa có nhân sự nào.")
                continue

            print("\n--- THÔNG TIN NHÂN SỰ ---")
            print("Loại:", type(current_employee).__name__)
            print("Tổ chức:", current_employee.company_name)
            print("Mã:", current_employee.employee_id)
            print("Tên:", current_employee.fullname)
            print("Giờ làm:", current_employee.working_hours)

            if isinstance(current_employee, (Lecturer, HybridManager)):
                print("Số ca dạy:", current_employee.teaching_slots)

            if isinstance(current_employee, (AdmissionStaff, HybridManager)):
                print(
                    "Doanh số:",
                    f"{current_employee.revenue_generated:,.0f} VND"
                )

            print("\nMRO:")
            for cls in current_employee.__class__.mro():
                print(cls.__name__)

        case "3":
            if current_employee is None:
                print("Chưa có nhân sự nào.")
                continue

            print("\n1. Ghi nhận đứng lớp")
            print("2. Cập nhật KPI / Doanh số")

            action = input("Chọn tác vụ: ")

            if action == "1":
                if isinstance(current_employee, (Lecturer, HybridManager)):
                    current_employee.conduct_class()
                    print("Ghi nhận thành công!")
                    print(
                        "Số ca dạy:",
                        current_employee.teaching_slots
                    )
                    print(
                        "Giờ làm:",
                        current_employee.working_hours
                    )
                else:
                    print("Chức năng chỉ dành cho giảng viên.")

            elif action == "2":
                try:
                    progress = float(input("Nhập giá trị cập nhật: "))
                    current_employee.update_kpi(progress)
                    print("Cập nhật thành công!")

                except ValueError as e:
                    print(e)

        case "4":
            if current_employee is None:
                print("Chưa có nhân sự nào.")
                continue

            salary = current_employee.calculate_salary()

            print("\n--- CHI TIẾT LƯƠNG ---")
            print("Tên:", current_employee.fullname)
            print("Loại:", type(current_employee).__name__)
            print("Lương:", f"{salary:,.0f} VND")

        case "5":
            if len(employees) < 2:
                print("Cần ít nhất 2 nhân sự.")
                continue

            print("\nDanh sách nhân sự:")

            for i in range(len(employees)):
                print(
                    f"{i}. {employees[i].fullname} - {employees[i].working_hours} giờ"
                )

            try:
                index = int(
                    input("Chọn nhân sự để so sánh: ")
                )

                other = employees[index]

                if current_employee < other:
                    print("Nhân sự hiện tại có giờ công ít hơn.")
                else:
                    print("Nhân sự hiện tại có giờ công nhiều hơn hoặc bằng.")

                print(
                    "Tổng giờ công:",
                    current_employee + other
                )

            except:
                print("Lựa chọn không hợp lệ.")

        case "6":
            if current_employee is None:
                print("Chưa có nhân sự nào.")
                continue

            amount = current_employee.calculate_salary()

            print("\n1. Vietcombank")
            print("2. Techcombank")

            bank = input("Chọn ngân hàng: ")

            if bank == "1":
                service = VietcombankCorporateService()

            elif bank == "2":
                service = TechcombankCorporateService()

            else:
                service = object()

            execute_payroll(
                service,
                current_employee,
                amount
            )

        case "7":
            print(
                "Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ.")