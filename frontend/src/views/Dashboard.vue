<template>
  <v-container>
    <h1 class="text-h4 mb-4">Dashboard</h1>
    
    <!-- Status Tiles -->
    <v-row>
      <v-col cols="12" md="4">
        <v-card color="grey-lighten-2">
          <v-card-title>Draft Lessons</v-card-title>
          <v-card-text class="text-h2">12</v-card-text>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card color="amber-lighten-2">
          <v-card-title>In Review</v-card-title>
          <v-card-text class="text-h2">5</v-card-text>
        </v-card>
      </v-col>
      <v-col cols="12" md="4">
        <v-card color="green-lighten-2">
          <v-card-title>Published</v-card-title>
          <v-card-text class="text-h2">42</v-card-text>
        </v-card>
      </v-col>
    </v-row>
    
    <!-- Warnings Panel -->
    <v-row class="mt-4">
      <v-col cols="12">
        <v-alert
          type="warning"
          variant="outlined"
          title="Attention Needed"
          text="3 Lessons have been returned for rework."
        ></v-alert>
      </v-col>
    </v-row>

    <!-- Recent Activity -->
    <v-row class="mt-4">
      <v-col cols="12">
        <v-card>
          <v-card-title>Recent Activity</v-card-title>
          <v-table>
            <thead>
              <tr>
                <th class="text-left">Action</th>
                <th class="text-left">User</th>
                <th class="text-left">Date</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in activities" :key="item.id">
                <td>{{ item.action }}</td>
                <td>{{ item.user }}</td>
                <td>{{ item.date }}</td>
              </tr>
            </tbody>
          </v-table>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref } from 'vue'

const activities = ref([
  { id: 1, action: 'Created Lesson "Shapes"', user: 'Creator', date: '2 mins ago' },
  { id: 2, action: 'Submitted "Colors" for review', user: 'Creator', date: '1 hour ago' },
  { id: 3, action: 'Approved "Alphabet"', user: 'Reviewer', date: '5 hours ago' },
])
</script>
