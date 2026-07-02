<template>
  <div class="container mt-4 mb-5">
    
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark mb-0">Student Management</h2>
      <router-link to="/admin/dashboard" class="btn btn-outline-dark shadow-sm">
        Back to Dashboard
      </router-link>
    </div>

    <div v-if="errorMessage" class="alert alert-danger alert-dismissible fade show shadow-sm">
      {{ errorMessage }}
      <button type="button" class="btn-close" @click="errorMessage = ''"></button>
    </div>

    <div v-if="successMessage" class="alert alert-success alert-dismissible fade show shadow-sm">
      {{ successMessage }}
      <button type="button" class="btn-close" @click="successMessage = ''"></button>
    </div>

    <div class="card shadow-sm border-0 mb-4 bg-white">
      <div class="card-body p-3 d-flex gap-3">
        <input 
          type="text" 
          v-model="searchQuery" 
          class="form-control bg-light border-0" 
          placeholder="Search by Name or Roll Number..."
        >
        <button class="btn btn-primary px-4 fw-bold shadow-sm">Search</button>
      </div>
    </div>

    <div class="card shadow-sm border-0">
      
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-primary" role="status"></div>
        <p class="mt-2 text-muted">Loading students...</p>
      </div>

      <div v-else class="table-responsive">
        <table class="table align-middle mb-0">
          <thead class="table-dark text-white">
            <tr>
              <th class="ps-4 py-3">Student Name</th>
              <th>Roll Number</th>
              <th>Department</th>
              <th class="text-center">Status</th>
              <th class="text-end pe-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="stu in filteredStudents" :key="stu.id">
              <td class="ps-4">
                <div class="fw-bold text-dark">{{ stu.student_name || 'N/A' }}</div>
                <small class="text-muted">{{ stu.student_email }}</small>
              </td>
              
              <td class="fw-bold" style="color: #d63384;">
                {{ stu.student_id_number }}
              </td>
              
              <td class="text-muted">
                {{ stu.department || 'Not Specified' }}
              </td>
              
              <td class="text-center">
                <span class="badge rounded-pill px-3 py-2" 
                      :class="stu.is_active ? 'bg-success' : 'bg-danger'">
                  {{ stu.is_active ? 'Active' : 'Blacklisted' }}
                </span>
              </td>
              
              <td class="text-end pe-4">
                <button 
                  @click="toggleStatus(stu)" 
                  class="btn btn-sm fw-bold shadow-sm px-3" 
                  :class="stu.is_active ? 'btn-danger' : 'btn-success'">
                  {{ stu.is_active ? 'Blacklist' : 'Re-activate' }}
                </button>
              </td>
            </tr>
            
            <tr v-if="filteredStudents.length === 0">
              <td colspan="5" class="text-center py-5 text-muted">
                No students match your search criteria.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AdminManageStudentsView',
  data() {
    return {
      students: [],
      searchQuery: '',
      isLoading: true,
      errorMessage: '',
      successMessage: ''
    };
  },
  computed: {
    filteredStudents() {
      if (!this.searchQuery) {
        return this.students;
      }
      const query = this.searchQuery.toLowerCase();
      return this.students.filter(stu => 
        (stu.student_name && stu.student_name.toLowerCase().includes(query)) ||
        (stu.student_id_number && stu.student_id_number.toLowerCase().includes(query))
      );
    }
  },
  methods: {
    async fetchStudents() {
      this.isLoading = true;
      try {
        const token = localStorage.getItem('access_token');
        const response = await axios.get('http://127.0.0.1:5000/api/admin/students', {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        this.students = response.data.students || response.data || [];
      } catch (error) {
        this.errorMessage = "Failed to load student data from the server.";
        console.error("Fetch Students Error:", error);
      } finally {
        this.isLoading = false;
      }
    },
    
    async toggleStatus(student) {
      // Clear previous messages
      this.errorMessage = '';
      this.successMessage = '';

      try {
        const token = localStorage.getItem('access_token');
        
        // Instant API call without the browser confirm popup
        await axios.patch(`http://127.0.0.1:5000/api/admin/students/${student.id}`, 
          { action: 'toggle_active' }, 
          { headers: { Authorization: `Bearer ${token}` } }
        );
        
        // Update UI instantly
        student.is_active = !student.is_active;
        
        // Show the green Bootstrap alert (matches Company Management behavior)
        const statusText = student.is_active ? 're-activated' : 'blacklisted';
        this.successMessage = `Student successfully ${statusText}.`;
        
        // Optional UX improvement: Auto-hide the success banner after 3 seconds
        setTimeout(() => {
            this.successMessage = '';
        }, 3000);

      } catch (error) {
        this.errorMessage = "Failed to update the student's status.";
        console.error("Toggle Status Error:", error);
      }
    }
  },
  mounted() {
    this.fetchStudents();
  }
};
</script>

  