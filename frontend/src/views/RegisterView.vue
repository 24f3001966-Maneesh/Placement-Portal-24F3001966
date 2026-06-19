<template>
    <div class="container mt-5">
      <div class="row justify-content-center">
        <div class="col-md-6 col-lg-5">
          <div class="card shadow-sm border-0 p-4">
            
            <div v-if="errorMessage" class="alert alert-danger" role="alert">
              {{ errorMessage }}
            </div>
            <div v-if="successMessage" class="alert alert-success" role="alert">
              {{ successMessage }}
            </div>
  
            <div v-if="currentStep === 1">
              <h2 class="text-center mb-4">Create Account</h2>
              
              <div class="mb-3">
                <label class="form-label fw-bold">Username</label>
                <input v-model="formData.username" type="text" class="form-control" placeholder="Enter username" required>
              </div>
              
              <div class="mb-3">
                <label class="form-label fw-bold">Password</label>
                <input v-model="formData.password" type="password" class="form-control" placeholder="Create a password" required>
              </div>
  
              <div class="mb-4">
                <label class="form-label fw-bold">Select Role</label>
                <select v-model="formData.role" class="form-select" required>
                  <option value="student">Student</option>
                  <option value="company">Company</option>
                </select>
              </div>
  
              <div class="d-grid">
                <button @click="goToNextStep" class="btn btn-primary">Next Step</button>
              </div>
              
              <p class="mt-4 text-center mb-0 text-muted">
                Already have an account? <router-link to="/login" class="text-primary text-decoration-none">Login here</router-link>
              </p>
            </div>
  
            <div v-if="currentStep === 2">
              <h2 class="text-center mb-4">{{ formData.role === 'student' ? 'Student' : 'Company' }} Details</h2>
  
              <div v-if="formData.role === 'student'">
                <div class="mb-3">
                  <label class="form-label fw-bold">Full Name</label>
                  <input v-model="formData.student_name" type="text" class="form-control" placeholder="John Doe" required>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-bold">ID Number</label>
                  <input v-model="formData.student_id_number" type="text" class="form-control" placeholder="e.g., 21f100..." required>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-bold">Department</label>
                  <input v-model="formData.department" type="text" class="form-control" placeholder="Computer Science" required>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-bold">Email Address</label>
                  <input v-model="formData.student_email" type="email" class="form-control" placeholder="john@example.com" required>
                </div>
              </div>
  
              <div v-if="formData.role === 'company'">
                <div class="mb-3">
                  <label class="form-label fw-bold">Company Name</label>
                  <input v-model="formData.company_name" type="text" class="form-control" placeholder="Tech Corp" required>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-bold">Industry</label>
                  <input v-model="formData.industry" type="text" class="form-control" placeholder="Software Development" required>
                </div>
                <div class="mb-3">
                  <label class="form-label fw-bold">HR Email</label>
                  <input v-model="formData.hr_email" type="email" class="form-control" placeholder="hr@techcorp.com" required>
                </div>
              </div>
  
              <div class="d-flex justify-content-between mt-4">
                <button @click="currentStep = 1" class="btn btn-outline-secondary" :disabled="isSubmitting">Back</button>
                <button @click="submitRegistration" class="btn btn-success" :disabled="isSubmitting">
                  {{ isSubmitting ? 'Registering...' : 'Complete Registration' }}
                </button>
              </div>
            </div>
  
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script setup>
  import { ref, reactive } from 'vue';
  import { useRouter } from 'vue-router';
  import api from '../services/api'; // Ensure this path correctly points to your api.js file
  
  const router = useRouter();
  
  // UI State Management
  const currentStep = ref(1);
  const errorMessage = ref('');
  const successMessage = ref('');
  const isSubmitting = ref(false);
  
  // Unified Data Payload
  const formData = reactive({
    username: '',
    password: '',
    role: 'student', // Default fallback
    
    // Student specific
    student_name: '',
    student_id_number: '',
    department: '',
    student_email: '',
    
    // Company specific
    company_name: '',
    industry: '',
    hr_email: ''
  });
  
  // Navigate to Step 2 with validation
  const goToNextStep = () => {
    errorMessage.value = ''; 
    if (formData.username && formData.password) {
      currentStep.value = 2;
    } else {
      errorMessage.value = "Username and password are required to proceed.";
    }
  };
  
  // API Submission Logic
  const submitRegistration = async () => {
    errorMessage.value = '';
    successMessage.value = '';
    isSubmitting.value = true;
  
    try {
      // Route to the correct Flask-RESTful endpoint
      const endpoint = formData.role === 'student' 
        ? '/auth/register/student' 
        : '/auth/register/company';
  
      // Execute API Call via configured Axios instance
      const response = await api.post(endpoint, formData);
  
      // Handle 201 Created Success
      successMessage.value = response.data.message;
      
      // Auto-redirect to login after a brief pause to read the success message
      setTimeout(() => {
        router.push('/login'); 
      }, 2000);
  
    } catch (error) {
      // Robust Error Handling for Flask responses (400, 403, 409, 500)
      if (error.response) {
        errorMessage.value = error.response.data.message || "An error occurred during registration.";
      } else if (error.request) {
        errorMessage.value = "Unable to connect to the server. Is your Flask backend running?";
      } else {
        errorMessage.value = "An unexpected error occurred.";
      }
    } finally {
      isSubmitting.value = false;
    }
  };
  </script>