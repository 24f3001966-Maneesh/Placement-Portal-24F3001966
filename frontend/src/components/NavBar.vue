<template>
    <nav class="navbar navbar-dark bg-dark mb-4 shadow-sm">
      <div class="container">
        <router-link class="navbar-brand fw-bold" to="/">Placement-Portal</router-link>
        
        <div>
          <template v-if="isLoggedIn">
            <span class="text-light me-3">Hi, {{ username }} ({{ userRole }})</span>
            <button @click="logout" class="btn btn-danger btn-sm">Logout</button>
          </template>
          
          <template v-else>
            <router-link class="btn btn-outline-light btn-sm me-2" to="/login">Login</router-link>
            <router-link class="btn btn-outline-light btn-sm" to="/signup">Signup</router-link>
          </template>
        </div>
      </div>
    </nav>
  </template>
  
  <script>
  export default {
    name: 'NavBar',
    data() {
      return {
        isLoggedIn: false,
        username: '',
        userRole: ''
      };
    },
    watch: {
      // Automatically re-evaluate auth state whenever the URL changes
      $route() {
        this.checkAuth();
      }
    },
    methods: {
      checkAuth() {
        this.isLoggedIn = !!localStorage.getItem('access_token');
        this.username = localStorage.getItem('username') || '';
        this.userRole = localStorage.getItem('user_role') || '';
      },
      logout() {
        // Clear all secure tokens
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_role');
        localStorage.removeItem('username');
        
        this.checkAuth();
        this.$router.push('/login');
      }
    },
    mounted() {
      this.checkAuth();
    }
  };
  </script>