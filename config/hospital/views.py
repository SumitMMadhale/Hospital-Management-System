
from django.shortcuts import render, redirect
from django.db.models import Sum
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.shortcuts import get_object_or_404
from .forms import PatientForm
from .models import Patient
from .forms import DoctorForm
from .models import Doctor
from .forms import PatientForm, DoctorForm, DepartmentForm
from .models import Patient, Doctor, Department, Appointment
from .forms import PrescriptionForm
from .models import Prescription
from .forms import BillingForm
from .models import Billing
from .forms import StaffForm
from .models import Staff

from .forms import (
    PatientForm,
    DoctorForm,
    DepartmentForm,
    AppointmentForm,
   
)
from .models import (
    Patient,
    Doctor,
    Department,
    Appointment,
    Prescription,
    Billing,
    Staff
)



@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def dashboard(request):

    context = {

        # Total Records
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'total_departments': Department.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_prescriptions': Prescription.objects.count(),
        'total_billings': Billing.objects.count(),
        'total_staff': Staff.objects.count(),

        # Appointment Details
        'recent_appointments': Appointment.objects.select_related(
            'patient',
            'doctor'
        ).order_by(
            '-appointment_date',
            '-appointment_time'
        )[:5],

        # Billing Details
        'total_revenue': Billing.objects.filter(
            payment_status='Paid'
        ).aggregate(
            total=Sum('amount')
        )['total'] or 0,

        'pending_payments': Billing.objects.filter(
            payment_status='Pending'
        ).count(),

        'recent_billings': Billing.objects.select_related(
            'patient'
        ).order_by('-id')[:5],
    }

    return render(
        request,
        'hospital/dashboard.html',
        context
    )




def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'registration/login.html')


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)



def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def patient_list(request):

    patients = Patient.objects.all().order_by('-id')

    return render(
        request,
        'hospital/patient_list.html',
        {'patients': patients}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def patient_add(request):

    if request.method == 'POST':

        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Patient added successfully!')
            return redirect('patient_list')

    else:
        form = PatientForm()

    return render(
        request,
        'hospital/patient_form.html',
        {'form': form, 'title': 'Add Patient'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def patient_edit(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == 'POST':

        form = PatientForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            messages.success(request, 'Patient updated successfully!')
            return redirect('patient_list')

    else:
        form = PatientForm(instance=patient)

    return render(
        request,
        'hospital/patient_form.html',
        {'form': form, 'title': 'Edit Patient'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def patient_delete(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient deleted successfully!')
        return redirect('patient_list')

    return render(
        request,
        'hospital/patient_confirm_delete.html',
        {'patient': patient}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def doctor_list(request):

    doctors = Doctor.objects.select_related(
        'department'
    ).all().order_by('-id')

    return render(
        request,
        'hospital/doctor_list.html',
        {'doctors': doctors}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def doctor_add(request):

    if request.method == 'POST':

        form = DoctorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor added successfully!')
            return redirect('doctor_list')

    else:
        form = DoctorForm()

    return render(
        request,
        'hospital/doctor_form.html',
        {'form': form, 'title': 'Add Doctor'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def doctor_edit(request, pk):

    doctor = get_object_or_404(Doctor, pk=pk)

    if request.method == 'POST':

        form = DoctorForm(request.POST, instance=doctor)

        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor updated successfully!')
            return redirect('doctor_list')

    else:
        form = DoctorForm(instance=doctor)

    return render(
        request,
        'hospital/doctor_form.html',
        {'form': form, 'title': 'Edit Doctor'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def doctor_delete(request, pk):

    doctor = get_object_or_404(Doctor, pk=pk)

    if request.method == 'POST':
        doctor.delete()
        messages.success(request, 'Doctor deleted successfully!')
        return redirect('doctor_list')

    return render(
        request,
        'hospital/doctor_confirm_delete.html',
        {'doctor': doctor}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def department_list(request):

    departments = Department.objects.all().order_by('-id')

    return render(
        request,
        'hospital/department_list.html',
        {'departments': departments}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def department_add(request):

    if request.method == 'POST':

        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Department added successfully!'
            )

            return redirect('department_list')

    else:
        form = DepartmentForm()

    return render(
        request,
        'hospital/department_form.html',
        {'form': form}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def department_edit(request, pk):

    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':

        form = DepartmentForm(
            request.POST,
            instance=department
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Department updated successfully!'
            )

            return redirect('department_list')

    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        'hospital/department_form.html',
        {
            'form': form,
            'department': department
        }
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def department_delete(request, pk):

    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':

        department.delete()

        messages.success(
            request,
            'Department deleted successfully!'
        )

        return redirect('department_list')

    return render(
        request,
        'hospital/department_confirm_delete.html',
        {'department': department}
    )

@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def appointment_list(request):

    appointments = Appointment.objects.select_related(
        'patient', 'doctor'
    ).order_by('-appointment_date', '-appointment_time')

    return render(
        request,
        'hospital/appointment_list.html',
        {'appointments': appointments}
  )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def appointment_add(request):

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Appointment added successfully!'
            )

            return redirect('appointment_list')

    else:
        form = AppointmentForm()

    return render(
        request,
        'hospital/appointment_form.html',
        {'form': form}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def appointment_edit(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk
    )

    if request.method == 'POST':

        form = AppointmentForm(
            request.POST,
            instance=appointment
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Appointment updated successfully!'
            )

            return redirect('appointment_list')

    else:
        form = AppointmentForm(instance=appointment)

    return render(
        request,
        'hospital/appointment_form.html',
        {
            'form': form,
            'appointment': appointment
        }
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def appointment_delete(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk
    )

    if request.method == 'POST':

        appointment.delete()

        messages.success(
            request,
            'Appointment deleted successfully!'
        )

        return redirect('appointment_list')

    return render(
        request,
        'hospital/appointment_confirm_delete.html',
        {'appointment': appointment}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def prescription_list(request):

    prescriptions = Prescription.objects.select_related(
        'appointment__patient',
        'appointment__doctor'
    ).all().order_by('-id')

    return render(
        request,
        'hospital/prescription_list.html',
        {'prescriptions': prescriptions}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def prescription_add(request):

    if request.method == 'POST':
        form = PrescriptionForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Prescription added successfully.')
            return redirect('prescription_list')

    else:
        form = PrescriptionForm()

    return render(
        request,
        'hospital/prescription_form.html',
        {'form': form, 'title': 'Add Prescription'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def prescription_edit(request, pk):

    prescription = get_object_or_404(Prescription, pk=pk)

    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=prescription)

        if form.is_valid():
            form.save()
            messages.success(request, 'Prescription updated successfully.')
            return redirect('prescription_list')

    else:
        form = PrescriptionForm(instance=prescription)

    return render(
        request,
        'hospital/prescription_form.html',
        {'form': form, 'title': 'Edit Prescription'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def prescription_delete(request, pk):

    prescription = get_object_or_404(Prescription, pk=pk)

    if request.method == 'POST':
        prescription.delete()
        messages.success(request, 'Prescription deleted successfully.')
        return redirect('prescription_list')

    return render(
        request,
        'hospital/prescription_confirm_delete.html',
        {'prescription': prescription}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def billing_list(request):

    billings = Billing.objects.select_related(
        'patient',
        'appointment__doctor'
    ).all().order_by('-id')

    return render(
        request,
        'hospital/billing_list.html',
        {'billings': billings}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def billing_add(request):

    if request.method == 'POST':
        form = BillingForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Bill added successfully.')
            return redirect('billing_list')

    else:
        form = BillingForm()

    return render(
        request,
        'hospital/billing_form.html',
        {'form': form, 'title': 'Add Bill'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def billing_edit(request, pk):

    billing = get_object_or_404(Billing, pk=pk)

    if request.method == 'POST':
        form = BillingForm(request.POST, instance=billing)

        if form.is_valid():
            form.save()
            messages.success(request, 'Bill updated successfully.')
            return redirect('billing_list')

    else:
        form = BillingForm(instance=billing)

    return render(
        request,
        'hospital/billing_form.html',
        {'form': form, 'title': 'Edit Bill'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def billing_delete(request, pk):

    billing = get_object_or_404(Billing, pk=pk)

    if request.method == 'POST':
        billing.delete()
        messages.success(request, 'Bill deleted successfully.')
        return redirect('billing_list')

    return render(
        request,
        'hospital/billing_confirm_delete.html',
        {'billing': billing}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def staff_list(request):

    staff_members = Staff.objects.all().order_by('-id')

    return render(
        request,
        'hospital/staff_list.html',
        {'staff_members': staff_members}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def staff_add(request):

    if request.method == 'POST':
        form = StaffForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member added successfully.')
            return redirect('staff_list')

    else:
        form = StaffForm()

    return render(
        request,
        'hospital/staff_form.html',
        {'form': form, 'title': 'Add Staff'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def staff_edit(request, pk):

    staff = get_object_or_404(Staff, pk=pk)

    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff)

        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member updated successfully.')
            return redirect('staff_list')

    else:
        form = StaffForm(instance=staff)

    return render(
        request,
        'hospital/staff_form.html',
        {'form': form, 'title': 'Edit Staff'}
    )


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)
def staff_delete(request, pk):

    staff = get_object_or_404(Staff, pk=pk)

    if request.method == 'POST':
        staff.delete()
        messages.success(request, 'Staff member deleted successfully.')
        return redirect('staff_list')

    return render(
        request,
        'hospital/staff_confirm_delete.html',
        {'staff': staff}
    )
