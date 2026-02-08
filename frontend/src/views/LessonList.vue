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
            <!-- Workflow Actions -->
            <v-tooltip text="Submit for Review">
                <template v-slot:activator="{ props }">
                    <v-btn 
                        v-if="item.status === 'draft'" 
                        icon="mdi-check" 
                        size="small" 
                        variant="tonal" 
                        color="primary"
                        v-bind="props"
                        @click.stop="updateStatus(item, 'review')"
                        :loading="updating === item.id"
                    ></v-btn>
                </template>
            </v-tooltip>

            <v-tooltip text="Approve Lesson">
                <template v-slot:activator="{ props }">
                    <v-btn 
                        v-if="item.status === 'review'" 
                        icon="mdi-check-decagram" 
                        size="small" 
                        variant="tonal" 
                        color="success"
                        v-bind="props"
                        @click.stop="updateStatus(item, 'approved')"
                        :loading="updating === item.id"
                    ></v-btn>
                </template>
            </v-tooltip>
            
             <v-tooltip text="Request Changes (Reject)">
                <template v-slot:activator="{ props }">
                    <v-btn 
                        v-if="item.status === 'review'" 
                        icon="mdi-close" 
                        size="small" 
                        variant="tonal" 
                        color="warning"
                        v-bind="props"
                        @click.stop="updateStatus(item, 'draft')"
                        :loading="updating === item.id"
                    ></v-btn>
                </template>
            </v-tooltip>

            <v-divider vertical class="mx-2"></v-divider>

            <v-btn icon="mdi-pencil" size="small" variant="text" color="primary" @click.stop="openEditDialog(item)"></v-btn>
            <v-btn icon="mdi-delete" size="small" variant="text" color="error" @click.stop="confirmDelete(item)"></v-btn>
            <v-btn icon="mdi-arrow-right" size="small" variant="text" :to="`/lessons/${item.id}`" @click.stop></v-btn>
        </template>
      </v-data-table>
    </v-card>

    <!-- Edit Dialog -->
    <v-dialog v-model="editDialog" max-width="500">
        <v-card>
            <v-card-title>Edit Lesson</v-card-title>
            <v-card-text>
                <v-text-field v-model="editedLesson.title" label="Title"></v-text-field>
                <v-textarea v-model="editedLesson.learning_objective" label="Learning Objective" rows="3"></v-textarea>
                <v-text-field v-model="editedLesson.duration_minutes" label="Duration (minutes)" type="number"></v-text-field>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn variant="text" @click="editDialog = false">Cancel</v-btn>
                <v-btn color="primary" @click="saveLesson" :loading="saving">Save</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>

    <!-- Delete Confirm Dialog -->
    <v-dialog v-model="deleteDialog" max-width="400">
        <v-card>
            <v-card-title>Delete Lesson?</v-card-title>
            <v-card-text>Are you sure you want to delete "<strong>{{ lessonToDelete?.title }}</strong>"? This cannot be undone.</v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn variant="text" @click="deleteDialog = false">Cancel</v-btn>
                <v-btn color="error" @click="deleteLesson" :loading="deleting">Delete</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import axios from '@/plugins/axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const lessons = ref([])
const loading = ref(false)

// Edit state
const editDialog = ref(false)
const saving = ref(false)
const editedLesson = reactive({
    id: null,
    title: '',
    learning_objective: '',
    duration_minutes: 0
})

// Delete state
const deleteDialog = ref(false)
const deleting = ref(false)
const lessonToDelete = ref(null)

const headers = [
  { title: 'Title', key: 'title' },
  { title: 'Status', key: 'status' },
  { title: 'Actions', key: 'actions', sortable: false, align: 'end' },
]

const fetchLessons = async () => {
  loading.value = true
  try {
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

const openEditDialog = (item) => {
    editedLesson.id = item.id
    editedLesson.title = item.title
    editedLesson.learning_objective = item.learning_objective // Assuming backend returns this in get_lessons? Need to check.
    // get_lessons implementation only returns id, title, subtopic_id, status.
    // So we need to fetch details or just update what we have. 
    // Ideally we fetch details first.
    // Or we just let them edit title for now.
    // Let's assume we want to edit what's available.
    // If we want to edit objective, we should fetch it.
    // For now let's just use what we have and maybe fetch full details if needed?
    // Actually `get_lessons` response in lesson_card.py: 
    // returns [{'id', 'title', 'subtopic_id', 'status'}].
    // So objective and duration are missing from the list view.
    // We should probably rely on the user opening the lesson to edit details, OR update get_lessons to return more data.
    // Or we fetch the single lesson when opening the dialog.
    axios.get(`/lesson/${item.id}`).then(res => {
        const data = res.data
        editedLesson.title = data.title
        editedLesson.learning_objective = data.learning_objective
        editedLesson.duration_minutes = data.duration_minutes
        editDialog.value = true
    })
}

const saveLesson = async () => {
    saving.value = true
    try {
        await axios.put(`/lesson/${editedLesson.id}`, {
            title: editedLesson.title,
            learning_objective: editedLesson.learning_objective,
            duration_minutes: editedLesson.duration_minutes
        })
        editDialog.value = false
        fetchLessons()
    } catch (e) {
        console.error(e)
    } finally {
        saving.value = false
    }
}

const confirmDelete = (item) => {
    lessonToDelete.value = item
    deleteDialog.value = true
}

const deleteLesson = async () => {
    if (!lessonToDelete.value) return
    deleting.value = true
    try {
        await axios.delete(`/lesson/${lessonToDelete.value.id}`)
        deleteDialog.value = false
        fetchLessons()
    } catch (e) {
        console.error(e)
    } finally {
        deleting.value = false
        lessonToDelete.value = null
    }
}

const updating = ref(null)
const updateStatus = async (item, newStatus) => {
    updating.value = item.id
    try {
        await axios.put(`/lesson/${item.id}/status`, { status: newStatus })
        fetchLessons()
    } catch (e) {
        console.error(e)
        // Optionally show error snackbar
    } finally {
        updating.value = null
    }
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
