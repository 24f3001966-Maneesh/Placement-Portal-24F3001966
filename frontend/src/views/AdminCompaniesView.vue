<template>
  <div class="container mt-4 mb-5">
    
    <!-- Header -->
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold text-dark">Company Management</h2>
      <router-link to="/admin/dashboard" class="btn btn-outline-dark shadow-sm">Back to Dashboard</router-link>
    </div>

    <!-- Alert Messages -->
    <div v-if="errorMessage" class="alert alert-danger alert-dismissible fade show shadow-sm">
      {{ errorMessage }}
      <button type="button" class="btn-close" @click="errorMessage = ''"></button>
    </div>

    <div v-if="successMessage" class="alert alert-success alert-dismissible fade show shadow-sm">
      {{ successMessage }}
      <button type="button" class="btn-close" @click="successMessage = ''"></button>
    </div>

    <!-- Search Bar Section -->
    <div class="card shadow-sm border-0 mb-4 bg-white">
      <div class="card-body p-3 d-flex gap-3">
        <input 
          type="text" 
          v-model="searchQuery" 
          class="form-control bg-light border-0" 
          placeholder="Search by Company Name..."
        >
        <button class="btn btn-primary px-4 fw-bold shadow-sm">Search</button>
      </div>
    </div>
  
    <!-- Company Data Table -->
    <div class="card shadow-sm border-0">
      
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-primary" role="status"></div>
        <p class="mt-2 text-muted">Loading companies...</p>
      </div>

      <div v-else class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="bg-light text-muted small text-uppercase">
            <tr>
              <th class="ps-4 py-3">Company Name</th>
              <th>Industry</th>
              <th>HR Contact</th>
              <th class="text-center">Approval Status</th>
              <th class="text-center">Account Status</th>
              <th class="text-end pe-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="company in filteredCompanies" :key="company.id">
              <td class="ps-4 fw-bold text-dark">{{ company.company_name }}</td>
              <td class="text-muted">{{ company.industry }}</td>
              <td>
                <div class="text-dark small fw-bold mb-1">HR Dept</div>
                <div class="text-muted small lh-1">{{ company.hr_email }}</div>
                <div class="text-muted small">{{ company.hr_contact }}</div>
              </td>
              
              <!-- Approval Status Badge -->
              <td class="text-center">
                <span class="badge rounded-pill px-3 py-2" 
                      :class="company.approval_status === 'Approved' ? 'bg-success' : 'bg-warning text-dark'">
                  {{ company.approval_status || 'Pending' }}
                </span>
              </td>

              <!-- Account Status Badge -->
              <td class="text-center">
                <span class="badge rounded-pill px-3 py-2" 
                      :class="company.is_active ? 'bg-success' : 'bg-dark'">
                  {{ company.is_active ? 'Active' : 'Blacklisted' }}
                </span>
              </td>

              <!-- Dynamic Actions -->
              <td class="text-end pe-4">
                
                <!-- If Company is Pending Approval -->
                <div v-if="company.approval_status !== 'Approved'" class="d-inline-flex gap-2">
                  <button @click="updateCompanyStatus(company.id, 'approve')" class="btn btn-sm btn-primary fw-bold shadow-sm px-3">
                    Approve
                  </button>
                  <button @click="updateCompanyStatus(company.id, 'reject')" class="btn btn-sm btn-danger fw-bold shadow-sm px-3">
                    Reject
                  </button>
                </div>
                
                <!-- If Company is Approved, show Active/Blacklisted toggles -->
                <div v-else class="d-inline-flex gap-2">
                  <button v-if="company.is_active" @click="toggleActiveStatus(company.id)" class="btn btn-sm btn-danger fw-bold shadow-sm px-3">
                    Deactivate
                  </button>
                  <button v-else @click="toggleActiveStatus(company.id)" class="btn btn-sm btn-success fw-bold shadow-sm px-3">
                    Reactivate
                  </button>
                </div>

              </td>
            </tr>
            <tr v-if="filteredCompanies.length === 0">
              <td colspan="6" class="text-center py-5 text-muted">
                No companies match your search criteria.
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
  name: 'AdminCompaniesView',
  data() {
    return {
      companies: [],
      searchQuery: '',
      isLoading: true,
      errorMessage: '',
      successMessage: ''
    };
  },
  computed: {
    // This instantly filters the table as the admin types in the search bar
    filteredCompanies() {
      if (!this.searchQuery) {
        return this.companies;
      }
      const query = this.searchQuery.toLowerCase();
      return this.companies.filter(company => 
        (company.company_name && company.company_name.toLowerCase().includes(query))
      );
    }
  },
  methods: {
    async fetchCompanies() {
      this.isLoading = true;
      try {
        const token = localStorage.getItem('access_token');
        const response = await axios.get('http://127.0.0.1:5000/api/admin/companies', {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        // Map the backend data to our state
        this.companies = response.data.companies || response.data || [];
      } catch (error) {
        this.errorMessage = "Failed to load companies from the server.";
        console.error(error);
      } finally {
        this.isLoading = false;
      }
    },
    
    // Unified method for Approving or Rejecting a company
    async updateCompanyStatus(companyId, action) {
      try {
        const token = localStorage.getItem('access_token');
        // Sends { action: 'approve' } or { action: 'reject' } to your backend
        await axios.patch(`http://127.0.0.1:5000/api/admin/companies/${companyId}`, { action: action }, {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        this.successMessage = `Company successfully ${action}d.`;
        this.fetchCompanies(); // Refresh the list
      } catch (error) {
        this.errorMessage = `Failed to ${action} company.`;
      }
    },

    // Method for Deactivating / Reactivating an already approved company
    async toggleActiveStatus(companyId) {
      try {
        const token = localStorage.getItem('access_token');
        // Sends the exact same payload structure we used in the Student Management view
        await axios.patch(`http://127.0.0.1:5000/api/admin/companies/${companyId}`, { action: 'toggle_active' }, {
          headers: { Authorization: `Bearer ${token}` }
        });
        
        this.successMessage = "Company account status updated successfully.";
        this.fetchCompanies(); // Refresh the list
      } catch (error) {
        this.errorMessage = "Failed to update company account status.";
      }
    }
  },
  mounted() {
    this.fetchCompanies();
  }
};
</script>