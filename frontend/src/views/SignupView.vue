<template>
    <div class="row justify-content-center mt-5 mb-5">
      <div class="col-md-6">
        <div class="card shadow-sm border-0">
          <div class="card-body p-4">
            <h2 class="text-center mb-4">Create Account</h2>
            
            <div v-if="errorMessage" class="alert alert-danger alert-dismissible fade show text-center">
              <strong>Error:</strong> {{ errorMessage }}
              <button type="button" class="btn-close" @click="errorMessage = ''"></button>
            </div>
            <div v-if="successMessage" class="alert alert-success alert-dismissible fade show text-center">
              {{ successMessage }}
            </div>
  
            <form @submit.prevent="nextStep" v-if="step === 1 && !successMessage">
              <h5 class="text-muted mb-3 border-bottom pb-2">Step 1: Account Details</h5>
              
              <div class="mb-3">
                <label class="form-label fw-bold">Username</label>
                <input type="text" v-model="formData.username" class="form-control" placeholder="Choose a unique username" required>
              </div>
              
              <div class="mb-3">
                <label class="form-label fw-bold">Password</label>
                <input type="password" v-model="formData.password" class="form-control" placeholder="Create a password" required>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">I am registering as a:</label>
                <select v-model="formData.role" class="form-select" required>
                  <option value="" disabled>Select Your Role</option>
                  <option value="Student">Student</option>
                  <option value="Company">Company</option>
                </select>
              </div>
  
              <div class="d-grid mt-4">
                <button type="submit" class="btn btn-primary">Next &raquo;</button>    
              </div>
            </form>
  
            <form @submit.prevent="submitSignup" v-if="step === 2 && formData.role === 'Student' && !successMessage">
              <h5 class="text-muted mb-3 border-bottom pb-2">Step 2: Student Profile</h5>
              
              <div class="mb-3">
                <label class="form-label fw-bold">Full Name</label>
                <input type="text" v-model="formData.student_name" class="form-control" placeholder="Enter your full name" required>
              </div>
  
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Roll Number / ID</label>
                  <input type="text" v-model="formData.student_id_number" class="form-control" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Department</label>
                  <select v-model="formData.department" class="form-select" required>
                    <option value="" disabled>Select...</option>
                    <option value="Computer Science">Computer Science</option>
                    <option value="Data Science">Data Science</option>
                    <option value="Electrical">Electrical</option>
                    <option value="Mechanical">Mechanical</option>
                  </select>
                </div>
              </div>
  
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Email Address</label>
                  <input type="email" v-model="formData.student_email" class="form-control" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Contact Number</label>
                  <input type="tel" v-model="formData.contact_info" class="form-control" pattern="[0-9]{10}" placeholder="10 digits" required>
                </div>
              </div>
  
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">Current CGPA</label>
                  <input type="number" step="0.01" v-model="formData.cgpa" class="form-control" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">Resume Link (Drive/URL)</label>
                  <input type="text" v-model="formData.resume_path" class="form-control">
                </div>
              </div>
  
              <div class="d-flex justify-content-between mt-4 border-top pt-3">
                <button type="button" class="btn btn-outline-secondary" @click="prevStep">&laquo; Back</button>
                <button type="submit" class="btn btn-success px-4" :disabled="isLoading">
                  {{ isLoading ? 'Registering...' : 'Complete Registration' }}
                </button>
              </div>
            </form>
  
            <form @submit.prevent="submitSignup" v-if="step === 2 && formData.role === 'Company' && !successMessage">
              <h5 class="text-muted mb-3 border-bottom pb-2">Step 2: Company Profile</h5>
  
              <div class="mb-3">
                <label class="form-label fw-bold">Company Name</label>
                <input type="text" v-model="formData.company_name" class="form-control" placeholder="Official Company Name" required>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">Industry</label>
                <select v-model="formData.industry" class="form-select" required>
                  <option value="" disabled>Select Industry Type</option>
                  <option value="IT Services">IT Services</option>
                  <option value="FinTech">FinTech</option>
                  <option value="Manufacturing">Manufacturing</option>
                  <option value="E-commerce">E-commerce</option>
                </select>
              </div>
  
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label fw-bold">HR Contact (Phone)</label>
                  <input type="tel" v-model="formData.hr_contact" class="form-control" pattern="[0-9]{10}" placeholder="10 digits" required>
                </div>
                <div class="col-md-6">
                  <label class="form-label fw-bold">HR Email</label>
                  <input type="email" v-model="formData.hr_email" class="form-control" required>
                </div>
              </div>
  
              <div class="mb-3">
                <label class="form-label fw-bold">Website</label>
                <input type="url" v-model="formData.website" class="form-control" placeholder="https://www.example.com">
              </div>
  
              <div class="d-flex justify-content-between mt-4 border-top pt-3">
                <button type="button" class="btn btn-outline-secondary" @click="prevStep">&laquo; Back</button>
                <button type="submit" class="btn btn-success px-4" :disabled="isLoading">
                  {{ isLoading ? 'Registering...' : 'Complete Registration' }}
                </button>
              </div>
            </form>
  
            <p class="mt-4 text-center mb-0" v-if="!successMessage">
              <span class="text-muted">Already have an account?</span>
              <router-link to="/login" class="btn btn-outline-primary btn-sm ms-2">Login here</router-link>
            </p>        
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'SignupView',
    data() {
      return {
        step: 1, // Controls which form fragment is shown
        isLoading: false,
        errorMessage: '',
        successMessage: '',
        // Centralized payload containing all possible fields
        formData: {
          username: '',
          password: '',
          role: '',
          
          // Student Fields
          student_name: '',
          department: '',
          student_id_number: '',
          student_email: '',
          contact_info: '',
          cgpa: '',
          resume_path: '',
          
          // Company Fields
          company_name: '',
          industry: '',
          hr_contact: '',
          hr_email: '',
          website: ''
        }
      };
    },
    methods: {
      nextStep() {
        // HTML5 validation already handled required fields for Step 1
        this.errorMessage = '';
        this.step = 2;
      },
      prevStep() {
        this.errorMessage = '';
        this.step = 1;
      },
      async submitSignup() {
        this.isLoading = true;
        this.errorMessage = '';
        
        try {
          // Send the unified payload. Your backend RegisterResource 
          // will safely extract only the fields it needs based on the role.
          await axios.post('http://127.0.0.1:5000/api/auth/register', this.formData);
          
          this.successMessage = "Account created successfully! Redirecting to login...";
          
          setTimeout(() => {
            this.$router.push('/login');
          }, 2000);
  
        } catch (error) {
          if (error.response && error.response.status === 409) {
             this.errorMessage = error.response.data.message || "Conflict: Username or Unique ID already exists.";
          } else if (error.response && error.response.data) {
             this.errorMessage = error.response.data.message;
          } else {
             this.errorMessage = "An unexpected error occurred connecting to the server.";
          }
        } finally {
          this.isLoading = false;
        }
      }
    }
  };
  </script>