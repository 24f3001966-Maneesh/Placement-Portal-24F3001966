from controllers.Authorization import RegisterResource, LoginResource
from controllers.Admin import AdminDashboardResource, AdminCompanyManagementResource, AdminDriveManagementResource, AdminDriveApplicationsResource, AdminStudentManagementResource, AdminSummaryResource
from controllers.company import CompanyDashboardResource, CompanyDriveResource, CompanyApplicationManagementResource,CompanyProfileResource,CompanyDriveItemResource
from controllers.student import StudentDashboardResource,StudentProfileResource,StudentDriveItemResource,StudentApplyResource,StudentApplicationHistoryResource,StudentExportResource


def register_api(api):
    # Auth Endpoints
    api.add_resource(RegisterResource, '/api/auth/register')
    api.add_resource(LoginResource, '/api/auth/login')
    
    # Admin Endpoints
    api.add_resource(AdminDashboardResource, '/api/admin/dashboard')
    api.add_resource(AdminSummaryResource, '/api/admin/summary')
    api.add_resource(AdminCompanyManagementResource, '/api/admin/companies', '/api/admin/companies/<int:company_id>')
    api.add_resource(AdminDriveManagementResource, '/api/admin/drives', '/api/admin/drives/<int:drive_id>')
    api.add_resource(AdminDriveApplicationsResource, '/api/admin/drives/<int:drive_id>/applications')
    api.add_resource(AdminStudentManagementResource, '/api/admin/students', '/api/admin/students/<int:student_id>')
    
    # Company Endpoints
    api.add_resource(CompanyDashboardResource, '/api/company/dashboard')
    api.add_resource(CompanyDriveResource, '/api/company/drives')
    api.add_resource(CompanyProfileResource, '/api/company/profile')  
    api.add_resource(CompanyDriveItemResource, '/api/company/drives/<int:drive_id>') 
    api.add_resource(CompanyApplicationManagementResource, '/api/company/drives/<int:drive_id>/applications')
    
    # Student Endpoints
    api.add_resource(StudentDashboardResource, '/api/student/dashboard')
    api.add_resource(StudentProfileResource, '/api/student/profile')
    api.add_resource(StudentDriveItemResource, '/api/student/drives/<int:drive_id>')
    api.add_resource(StudentApplyResource, '/api/student/apply')
    api.add_resource(StudentApplicationHistoryResource, '/api/student/applications')

    # Celery
    api.add_resource(StudentExportResource, '/api/student/export')