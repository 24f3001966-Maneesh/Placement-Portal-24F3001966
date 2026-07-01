<template>
    <div class="row justify-content-center mt-5">
      <div class="col-md-5">
        <div class="card shadow-sm border-0">
          <div class="card-body p-4">
            <h2 class="text-center mb-4">Login</h2>
  
            <div v-if="errorMessage" class="alert alert-danger alert-dismissible fade show text-center">
              {{ errorMessage }}
              <button type="button" class="btn-close" @click="errorMessage = ''"></button>
            </div>
            
            <form @submit.prevent="submitLogin">
              <div class="mb-3">
                <label class="form-label">Username</label>
                <input type="text" v-model="formData.username" class="form-control" placeholder="Enter your username" required>
              </div>
              
              <div class="mb-3">
                <label class="form-label">Password</label>
                <input type="password" v-model="formData.password" class="form-control" placeholder="Enter your password" required>
              </div>
  
              <div class="d-grid mt-4">
                <button type="submit" class="btn btn-success" :disabled="isLoading">
                  {{ isLoading ? 'Logging in...' : 'Login' }}
                </button>    
              </div>
            </form>
  
            <p class="mt-4 text-center mb-0">
              <span class="text-muted">Don't have an account?</span>
              <router-link to="/signup" class="btn btn-outline-success btn-sm ms-2">Sign up here</router-link>
            </p>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    name: 'LoginView',
    data() {
      return {
        formData: {
          username: '',
          password: ''
        },
        errorMessage: '',
        isLoading: false
      };
    },
    methods: {
      async submitLogin() {
        this.isLoading = true;
        this.errorMessage = '';
        
        try {
          // Using the exact Axios syntax requested
          const response = await axios.post('http://127.0.0.1:5000/api/auth/login', this.formData);
          
          // Store backend claims
          localStorage.setItem('access_token', response.data.access_token);
          localStorage.setItem('user_role', response.data.role);
          localStorage.setItem('username', response.data.username);
  
          // Programmatic routing based on role
          if (response.data.role === 'Admin') this.$router.push('/admin/dashboard');
          else if (response.data.role === 'Company') this.$router.push('/company/dashboard');
          else if (response.data.role === 'Student') this.$router.push('/student/dashboard');
  
        } catch (error) {
          if (error.response && error.response.data) {
            this.errorMessage = error.response.data.message;
          } else {
            this.errorMessage = "Server connection failed. Please check your backend.";
          }
        } finally {
          this.isLoading = false;
        }
      }
    }
  };
  </script>