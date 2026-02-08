<template>
  <v-container>
    <div class="d-flex align-center mb-4">
      <h1 class="text-h4">All Lessons</h1>
      <v-spacer></v-spacer>
      <v-btn color="primary" prepend-icon="mdi-plus" to="/lessons/new">Create Lesson</v-btn>
    </div>

    <v-card border flat>
      <v-data-table
        :headers="headers"
        :items="lessons"
        :loading="loading"
        hover
        @click:row="openLesson"
      >
        <template v-slot:item.status="{ item }">
          <v-chip :color="getStatusColor(item.status)" size="small" class="text-capitalize">
            {{ item.status }}
          </v-chip>
        </template>
        
        <template v-slot:item.actions="{ item }">
            <v-btn icon="mdi-pencil" size="small" variant="text" :to="`/lessons/${item.id}`" @click.stop></v-btn>
        </template>
      </v-data-table>
    </v-card>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from '@/plugins/axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const lessons = ref([])
const loading = ref(false)

const headers = [
  { title: 'Title', key: 'title' },
  { title: 'Status', key: 'status' },
  { title: 'Actions', key: 'actions', sortable: false, align: 'end' },
]

const fetchLessons = async () => {
  loading.value = true
  try {
    // We might need to update the backend to support getting ALL lessons without subtopic filter
    // Or we can just use the existing endpoint if it supports optional filter
    const res = await axios.get('/lesson') 
    lessons.value = res.data
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const openLesson = (e, { item }) => {
  router.push(`/lessons/${item.id}`)
}

const getStatusColor = (status) => {
  const map = {
    draft: 'grey',
    review: 'orange',
    approved: 'blue',
    published: 'green'
  }
  return map[status] || 'grey'
}

onMounted(() => {
  fetchLessons()
})
</script>
