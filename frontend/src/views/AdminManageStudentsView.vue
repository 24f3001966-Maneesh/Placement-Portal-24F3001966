<template>
    <div class="container mt-4 mb-5">
      <div class="d-flex justify-content-between align-items-center mb-4">
        <h2 class="fw-bold text-dark">Student Management</h2>
        <router-link to="/admin/dashboard" class="btn btn-outline-dark btn-sm">&laquo; Back to Dashboard</router-link>
      </div>
      <div class="card shadow-sm border-0">
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-dark">
              <tr>
                <th class="ps-4">Student Name</th>
                <th>Roll Number</th>
                <th>Department</th>
                <th class="text-center">Status</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="stu in students" :key="stu.id">
                <td class="ps-4">
                  <div class="fw-bold">{{ stu.student_name }}</div>
                  <small class="text-muted">{{ stu.student_email }}</small>
                </td>
                <td><code>{{ stu.student_id_number }}</code></td>
                <td>{{ stu.department }}</td>
                <td class="text-center">
                  <span class="badge rounded-pill px-3" :class="stu.is_active ? 'bg-success' : 'bg-danger'">
                    {{ stu.is_active ? 'Active' : 'Blacklisted' }}
                  </span>
                </td>
                <td class="text-end pe-4">
                  <button @click="toggleStatus(stu.id)" class="btn btn-sm shadow-sm" :class="stu.is_active ? 'btn-danger' : 'btn-success'">
                    {{ stu.is_active ? 'Blacklist' : 'Re-activate' }}
                  </button>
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
    data() { return { students: [] }; },
    methods: {
      async fetchStudents() {
        const token = localStorage.getItem('access_token');
        // Adjust endpoint if your init.py differs
        const res = await axios.get('http://127.0.0.1:5000/api/admin/students', { headers: { Authorization: `Bearer ${token}` } });
        this.students = res.data;
      },
      async toggleStatus(id) {
        const token = localStorage.getItem('access_token');
        await axios.patch(`http://127.0.0.1:5000/api/admin/students/${id}`, { action: 'toggle_active' }, { headers: { Authorization: `Bearer ${token}` } });
        this.fetchStudents();
      }
    },
    mounted() { this.fetchStudents(); }
  };
  </script>
  