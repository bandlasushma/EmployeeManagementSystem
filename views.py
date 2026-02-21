from django.shortcuts import render 
from application1.models import Employees 
from django.http import HttpResponse 
import random

# Create 10 sample employees with IDs 1-10
def create_sample_employees():
    # Only create if no employees exist
    if Employees.objects.count() == 0:
        employees_data = [
            {"id": 1, "First_Name": "John", "Last_Name": "Smith", "Username": "emp001", "P1": "pass001", "P2": "pass001", "Email": "john.smith@company.com", "Mobile_Number": "9876543001"},
            {"id": 2, "First_Name": "Sarah", "Last_Name": "Johnson", "Username": "emp002", "P1": "pass002", "P2": "pass002", "Email": "sarah.j@company.com", "Mobile_Number": "9876543002"},
            {"id": 3, "First_Name": "Michael", "Last_Name": "Brown", "Username": "emp003", "P1": "pass003", "P2": "pass003", "Email": "michael.b@company.com", "Mobile_Number": "9876543003"},
            {"id": 4, "First_Name": "Emily", "Last_Name": "Davis", "Username": "emp004", "P1": "pass004", "P2": "pass004", "Email": "emily.d@company.com", "Mobile_Number": "9876543004"},
            {"id": 5, "First_Name": "David", "Last_Name": "Wilson", "Username": "emp005", "P1": "pass005", "P2": "pass005", "Email": "david.w@company.com", "Mobile_Number": "9876543005"},
            {"id": 6, "First_Name": "Jessica", "Last_Name": "Martinez", "Username": "emp006", "P1": "pass006", "P2": "pass006", "Email": "jessica.m@company.com", "Mobile_Number": "9876543006"},
            {"id": 7, "First_Name": "Christopher", "Last_Name": "Anderson", "Username": "emp007", "P1": "pass007", "P2": "pass007", "Email": "chris.a@company.com", "Mobile_Number": "9876543007"},
            {"id": 8, "First_Name": "Amanda", "Last_Name": "Taylor", "Username": "emp008", "P1": "pass008", "P2": "pass008", "Email": "amanda.t@company.com", "Mobile_Number": "9876543008"},
            {"id": 9, "First_Name": "Daniel", "Last_Name": "Thomas", "Username": "emp009", "P1": "pass009", "P2": "pass009", "Email": "daniel.t@company.com", "Mobile_Number": "9876543009"},
            {"id": 10, "First_Name": "Michelle", "Last_Name": "Garcia", "Username": "emp010", "P1": "pass010", "P2": "pass010", "Email": "michelle.g@company.com", "Mobile_Number": "9876543010"},
        ]
        for emp_data in employees_data:
            Employees.objects.create(**emp_data)

def Test_Case1(request):
    create_sample_employees()
    return HttpResponse("<h1><tt>10 Sample Employees Created Successfully!</tt></h1>")

def view_employees(request):
    # Always create fresh 10 employees
    create_sample_employees()
    employees = Employees.objects.all()[:10]  # Limit to 10 employees
    html = """
    <html>
    <head>
        <title>Employee Records (10 Employees)</title>
        <style>
            body { font-family: Arial; padding: 20px; background: #f5f5f5; }
            h1 { color: #333; text-align: center; }
            table { border-collapse: collapse; width: 100%; background: white; }
            th { background: #4CAF50; color: white; padding: 12px; text-align: left; }
            td { padding: 10px; border: 1px solid #ddd; }
            tr:nth-child(even) { background: #f2f2f2; }
            tr:hover { background: #ddd; }
            .nav { margin-bottom: 20px; text-align: center; }
            .nav a { margin: 5px; padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; }
            .nav a:hover { background: #1976D2; }
            .emp-card { background: white; padding: 15px; margin: 10px; border-radius: 10px; display: inline-block; width: 200px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/register/">Register New Employee</a>
            <a href="/login/">Login</a>
        </div>
        <h1>Employee Records (10 Employees)</h1>
        <table>
            <tr>
                <th>ID</th>
                <th>First Name</th>
                <th>Last Name</th>
                <th>Username</th>
                <th>Email</th>
                <th>Mobile Number</th>
            </tr>
    """
    for emp in employees:
        html += """
            <tr>
                <td>""" + str(emp.id) + """</td>
                <td>""" + emp.First_Name + """</td>
                <td>""" + emp.Last_Name + """</td>
                <td>""" + emp.Username + """</td>
                <td>""" + emp.Email + """</td>
                <td>""" + emp.Mobile_Number + """</td>
            </tr>
        """
    html += """
        </table>
        <br>
        <p style="text-align:center;">Total Employees: 10</p>
        <h2 style="text-align:center;">Employee Cards View</h2>
    """
    
    for emp in employees:
        html += """
        <div class="emp-card">
            <h3>""" + emp.First_Name + """ """ + emp.Last_Name + """</h3>
            <p><strong>ID:</strong> """ + str(emp.id) + """</p>
            <p><strong>Username:</strong> """ + emp.Username + """</p>
            <p><strong>Email:</strong> """ + emp.Email + """</p>
            <p><strong>Mobile:</strong> """ + emp.Mobile_Number + """</p>
        </div>
        """
    
    html += """
    </body>
    </html>
    """
    return HttpResponse(html)

def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        
        emp = Employees.objects.create(
            First_Name=first_name,
            Last_Name=last_name,
            Username=username,
            P1=password,
            P2=password,
            Email=email,
            Mobile_Number=mobile
        )
        emp.save()
        return HttpResponse("""
            <html>
            <head>
                <style>
                    body { font-family: Arial; padding: 50px; text-align: center; background: #f5f5f5; }
                    h1 { color: #4CAF50; }
                    a { display: inline-block; margin: 10px; padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; }
                    a:hover { background: #1976D2; }
                </style>
            </head>
            <body>
                <h1>Registration Successful!</h1>
                <h2>Welcome, """ + first_name + """ """ + last_name + """!</h2>
                <p>Your Username: """ + username + """</p>
                <p>Your Password: """ + password + """</p>
                <a href="/login/">Login Now</a>
                <a href="/employees/">View All Employees</a>
            </body>
            </html>
        """)
    
    html = """
    <html>
    <head>
        <title>Employee Registration</title>
        <style>
            body { font-family: Arial; padding: 20px; background: #f5f5f5; }
            h1 { color: #333; text-align: center; }
            form { background: white; padding: 30px; border-radius: 10px; max-width: 500px; margin: 0 auto; }
            label { display: block; margin-top: 15px; font-weight: bold; }
            input { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ddd; border-radius: 5px; box-sizing: border-box; }
            button { margin-top: 20px; padding: 12px 30px; background: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
            button:hover { background: #45a049; }
            .nav { margin-bottom: 20px; text-align: center; }
            .nav a { margin: 5px; padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/employees/">View Employees</a>
            <a href="/login/">Login</a>
        </div>
        <h1>Employee Registration Form</h1>
        <form method="POST">
            <label>First Name:</label>
            <input type="text" name="first_name" required>
            
            <label>Last Name:</label>
            <input type="text" name="last_name" required>
            
            <label>Username:</label>
            <input type="text" name="username" required>
            
            <label>Password:</label>
            <input type="password" name="password" required>
            
            <label>Email:</label>
            <input type="email" name="email" required>
            
            <label>Mobile Number:</label>
            <input type="text" name="mobile" required>
            
            <button type="submit">Register</button>
        </form>
    </body>
    </html>
    """
    return HttpResponse(html)

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        try:
            employee = Employees.objects.get(Username=username, P1=password)
            return HttpResponse("""
            <html>
            <head>
                <style>
                    body { font-family: Arial; padding: 50px; text-align: center; background: #f5f5f5; }
                    h1 { color: #4CAF50; }
                    .info { background: white; padding: 20px; border-radius: 10px; max-width: 400px; margin: 20px auto; }
                    a { display: inline-block; margin: 10px; padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; }
                </style>
            </head>
            <body>
                <h1>Login Successful!</h1>
                <div class="info">
                    <h2>Welcome Back!</h2>
                    <p><strong>Name:</strong> """ + employee.First_Name + """ """ + employee.Last_Name + """</p>
                    <p><strong>Username:</strong> """ + employee.Username + """</p>
                    <p><strong>Email:</strong> """ + employee.Email + """</p>
                    <p><strong>Mobile:</strong> """ + employee.Mobile_Number + """</p>
                </div>
                <a href="/employees/">View All Employees</a>
                <a href="/login/">Logout</a>
            </body>
            </html>
            """)
        except Employees.DoesNotExist:
            return HttpResponse("""
            <html>
            <head>
                <style>
                    body { font-family: Arial; padding: 50px; text-align: center; background: #f5f5f5; }
                    h1 { color: #f44336; }
                    a { display: inline-block; margin: 10px; padding: 10px 20px; background: #2196F3; color: white; text-decoration: none; border-radius: 5px; }
                </style>
            </head>
            <body>
                <h1>Invalid Username or Password!</h1>
                <p>Please check your credentials and try again.</p>
                <a href="/login/">Try Again</a>
                <a href="/register/">Register New Employee</a>
            </body>
            </html>
            """)
    
    html = """
    <html>
    <head>
        <title>Employee Login</title>
        <style>
            body { font-family: Arial; padding: 20px; background: #f5f5f5; }
            h1 { color: #333; text-align: center; }
            form { background: white; padding: 30px; border-radius: 10px; max-width: 400px; margin: 0 auto; }
            label { display: block; margin-top: 15px; font-weight: bold; }
            input { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ddd; border-radius: 5px; box-sizing: border-box; }
            button { margin-top: 20px; padding: 12px 30px; background: #2196F3; color: white; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; width: 100%; }
            button:hover { background: #1976D2; }
            .nav { margin-bottom: 20px; text-align: center; }
            .nav a { margin: 5px; padding: 10px 20px; background: #4CAF50; color: white; text-decoration: none; border-radius: 5px; }
            .demo { background: #fff3cd; padding: 10px; border-radius: 5px; margin-bottom: 15px; }
        </style>
    </head>
    <body>
        <div class="nav">
            <a href="/employees/">View Employees</a>
            <a href="/register/">Register</a>
        </div>
        <h1>Employee Login</h1>
        <div class="demo">
            <strong>Demo Credentials:</strong><br>
            Username: emp001 - Password: pass001<br>
            Username: emp002 - Password: pass002<br>
            (or create a new account)
        </div>
        <form method="POST">
            <label>Username:</label>
            <input type="text" name="username" required>
            
            <label>Password:</label>
            <input type="password" name="password" required>
            
            <button type="submit">Login</button>
        </form>
    </body>
    </html>
    """
    return HttpResponse(html)
