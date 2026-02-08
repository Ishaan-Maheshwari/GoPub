<template>
  <v-container fluid class="fill-height pa-0">
    <v-row class="fill-height ma-0">
      <!-- Left Tree Pane -->
      <v-col cols="12" md="4" lg="3" class="border-e pa-0 d-flex flex-column">
        <v-toolbar density="compact" color="grey-lighten-4">
            <v-toolbar-title class="text-subtitle-1 font-weight-bold">Curriculum</v-toolbar-title>
            <v-spacer></v-spacer>
            <v-btn icon="mdi-plus" size="small" @click="openCreateDialog('Medium', null)" title="Add Medium"></v-btn>
            <v-btn icon="mdi-refresh" size="small" @click="fetchMediums" title="Refresh"></v-btn>
        </v-toolbar>
        
        <div class="overflow-y-auto flex-grow-1">
             <v-list v-if="loading.mediums">
                 <v-list-item><v-progress-linear indeterminate></v-progress-linear></v-list-item>
             </v-list>
             
             <v-list v-else density="compact" nav>
                <!-- Mediums -->
                <v-list-group value="Mediums">
                    <template v-slot:activator="{ props }">
                      <v-list-item v-bind="props" prepend-icon="mdi-domain" title="Mediums"></v-list-item>
                    </template>

                    <v-list-group v-for="medium in mediums" :key="medium.id" :value="medium.id">
                        <template v-slot:activator="{ props }">
                            <v-list-item 
                                v-bind="props" 
                                :title="medium.name" 
                                @click="selectItem(medium, 'Medium')"
                                @click.stop="toggleExpand(medium, 'Medium')"
                            >
                                <template v-slot:append>
                                    <v-btn icon="mdi-plus" variant="text" density="compact" size="x-small" @click.stop="openCreateDialog('Course', medium.id)"></v-btn>
                                </template>
                            </v-list-item>
                        </template>

                        <!-- Courses -->
                        <div v-if="medium.loading" class="px-4"><v-progress-circular indeterminate size="20"></v-progress-circular></div>
                        <template v-else>
                            <v-list-group v-for="course in medium.children" :key="course.id" :value="course.id">
                                <template v-slot:activator="{ props }">
                                    <v-list-item 
                                        v-bind="props" 
                                        :title="course.name"
                                        @click="selectItem(course, 'Course')"
                                        @click.stop="toggleExpand(course, 'Course')"
                                    >
                                        <template v-slot:append>
                                            <v-btn icon="mdi-plus" variant="text" density="compact" size="x-small" @click.stop="openCreateDialog('Grade', course.id)"></v-btn>
                                        </template>
                                    </v-list-item>
                                </template>

                                <!-- Grades -->
                                <div v-if="course.loading" class="px-4"><v-progress-circular indeterminate size="20"></v-progress-circular></div>
                                <template v-else>
                                    <v-list-group v-for="grade in course.children" :key="grade.id" :value="grade.id">
                                        <template v-slot:activator="{ props }">
                                            <v-list-item 
                                                v-bind="props" 
                                                :title="grade.grade_label"
                                                @click="selectItem(grade, 'Grade')"
                                                @click.stop="toggleExpand(grade, 'Grade')"
                                            >
                                                <template v-slot:append>
                                                    <v-btn icon="mdi-plus" variant="text" density="compact" size="x-small" @click.stop="openCreateDialog('Module', grade.id)"></v-btn>
                                                </template>
                                            </v-list-item>
                                        </template>
                                        
                                        <!-- Modules -->
                                        <div v-if="grade.loading" class="px-4"><v-progress-circular indeterminate size="20"></v-progress-circular></div>
                                        <template v-else>
                                            <v-list-group v-for="mod in grade.children" :key="mod.id" :value="mod.id">
                                                <template v-slot:activator="{ props }">
                                                    <v-list-item 
                                                        v-bind="props" 
                                                        :title="mod.title"
                                                        @click="selectItem(mod, 'Module')"
                                                        @click.stop="toggleExpand(mod, 'Module')"
                                                    >
                                                        <template v-slot:append>
                                                            <v-btn icon="mdi-plus" variant="text" density="compact" size="x-small" @click.stop="openCreateDialog('Topic', mod.id)"></v-btn>
                                                        </template>
                                                    </v-list-item>
                                                </template>

                                                 <!-- Topics -->
                                                <div v-if="mod.loading" class="px-4"><v-progress-circular indeterminate size="20"></v-progress-circular></div>
                                                <template v-else>
                                                    <v-list-group v-for="topic in mod.children" :key="topic.id" :value="topic.id">
                                                        <template v-slot:activator="{ props }">
                                                            <v-list-item 
                                                                v-bind="props" 
                                                                :title="topic.title"
                                                                @click="selectItem(topic, 'Topic')"
                                                                @click.stop="toggleExpand(topic, 'Topic')"
                                                            >
                                                                <template v-slot:append>
                                                                    <v-btn icon="mdi-plus" variant="text" density="compact" size="x-small" @click.stop="openCreateDialog('Subtopic', topic.id)"></v-btn>
                                                                </template>
                                                            </v-list-item>
                                                        </template>

                                                        <!-- Subtopics -->
                                                        <div v-if="topic.loading" class="px-4"><v-progress-circular indeterminate size="20"></v-progress-circular></div>
                                                        <template v-else>
                                                            <v-list-item 
                                                                v-for="sub in topic.children" 
                                                                :key="sub.id" 
                                                                :title="sub.title"
                                                                @click="selectItem(sub, 'Subtopic')"
                                                            >
                                                                <template v-slot:prepend>
                                                                    <v-icon icon="mdi-file-document-outline" size="small"></v-icon>
                                                                </template>
                                                            </v-list-item>
                                                            <v-list-item v-if="topic.children?.length === 0" title="No subtopics" disabled density="compact"></v-list-item>
                                                        </template>
                                                    </v-list-group>
                                                </template>
                                            </v-list-group>
                                        </template>
                                    </v-list-group>
                                </template>
                            </v-list-group>
                        </template>
                    </v-list-group>
                </v-list-group>
             </v-list>
        </div>
      </v-col>

      <!-- Right Content Pane -->
      <v-col cols="12" md="8" lg="9" class="pa-4 bg-grey-lighten-5">
        <v-card v-if="selectedItem" border flat>
            <v-toolbar color="white" density="comfortable">
                 <v-toolbar-title>
                    {{ getItemName(selectedItem.item) }}
                    <v-chip class="ml-2" size="small" color="primary" label>{{ selectedItem.type }}</v-chip>
                </v-toolbar-title>
                <v-spacer></v-spacer>
            </v-toolbar>
            
            <v-divider></v-divider>

            <v-card-text>
                <v-row>
                    <v-col cols="12" md="6">
                        <div class="text-caption text-grey">ID</div>
                        <div class="text-body-1">{{ selectedItem.item.id }}</div>
                    </v-col>
                    <v-col cols="12" md="6" v-if="selectedItem.item.board">
                        <div class="text-caption text-grey">Board</div>
                        <div class="text-body-1">{{ selectedItem.item.board }}</div>
                    </v-col>
                     <v-col cols="12" md="6" v-if="selectedItem.item.order_index !== undefined">
                        <div class="text-caption text-grey">Order Index</div>
                        <div class="text-body-1">{{ selectedItem.item.order_index }}</div>
                    </v-col>
                </v-row>

                <!-- Lessons List for Subtopic -->
                <div v-if="selectedItem.type === 'Subtopic'" class="mt-6">
                    <div class="d-flex align-center mb-2">
                        <h3 class="text-h6">Lessons</h3>
                        <v-spacer></v-spacer>
                        <v-btn color="primary" prepend-icon="mdi-plus" size="small" :to="`/lessons/new?subtopic_id=${selectedItem.item.id}`">Add Lesson</v-btn>
                    </div>
                    
                    <v-list v-if="lessonsLoading">
                        <v-list-item><v-progress-linear indeterminate></v-progress-linear></v-list-item>
                    </v-list>
                    
                    <v-list v-else-if="lessons.length > 0" border rounded>
                        <v-list-item
                            v-for="lesson in lessons"
                            :key="lesson.id"
                            :title="lesson.title"
                            :subtitle="lesson.status"
                        >
                            <template v-slot:append>
                                <v-btn icon="mdi-pencil" size="small" variant="text" :to="`/lessons/${lesson.id}`"></v-btn>
                            </template>
                        </v-list-item>
                    </v-list>

                    <v-alert v-else type="info" variant="tonal" density="compact" class="mb-4">
                        No lessons found. Create one to get started.
                    </v-alert>
                </div>
            </v-card-text>
        </v-card>
        
        <div v-else class="d-flex fill-height align-center justify-center text-grey-darken-1">
            <div class="text-center">
                <v-icon icon="mdi-school" size="64" color="grey-lighten-2" class="mb-4"></v-icon>
                <div class="text-h6">Select an item from the curriculum tree</div>
                <div class="text-body-2">Or add a new Medium to get started</div>
            </div>
        </div>
      </v-col>
    </v-row>

    <CreateEntityDialog 
        v-model="createDialog.open" 
        :type="createDialog.type" 
        :parent-id="createDialog.parentId"
        @save="handleCreate"
    />
  </v-container>
</template>

<script setup>
import { ref, onMounted, reactive, watch } from 'vue'
import axios from '@/plugins/axios'
import CreateEntityDialog from '@/components/CreateEntityDialog.vue'

const mediums = ref([])
const loading = reactive({
    mediums: false
})
const selectedItem = ref(null)
const lessons = ref([])
const lessonsLoading = ref(false)

const createDialog = reactive({
    open: false,
    type: '',
    parentId: null
})

watch(selectedItem, async (newVal) => {
    if (newVal && newVal.type === 'Subtopic') {
        fetchLessons(newVal.item.id)
    } else {
        lessons.value = []
    }
})

const fetchLessons = async (subtopicId) => {
    lessonsLoading.value = true
    try {
        const res = await axios.get(`/lesson?subtopic_id=${subtopicId}`)
        lessons.value = res.data
    } catch (e) {
        console.error(e)
    } finally {
        lessonsLoading.value = false
    }
}

const openCreateDialog = (type, parentId) => {
    createDialog.type = type
    createDialog.parentId = parentId
    createDialog.open = true
}

const handleCreate = async (data) => {
    try {
        let endpoint = ''
        let payload = {}

        const { type, parentId, name, board, order_index } = data

        if (type === 'Medium') {
            endpoint = '/curriculum/medium'
            payload = { name, board }
        } else if (type === 'Course') {
            endpoint = '/curriculum/course'
            payload = { medium_id: parentId, name }
        } else if (type === 'Grade') {
            endpoint = '/curriculum/grade'
            payload = { course_id: parentId, grade_label: name }
        } else if (type === 'Module') {
            endpoint = '/curriculum/module'
            payload = { grade_id: parentId, title: name, order_index: parseInt(order_index) }
        } else if (type === 'Topic') {
            endpoint = '/curriculum/topic'
            payload = { module_id: parentId, title: name, order_index: parseInt(order_index) }
        } else if (type === 'Subtopic') {
            endpoint = '/curriculum/subtopic'
            payload = { topic_id: parentId, title: name, order_index: parseInt(order_index) }
        }

        await axios.post(endpoint, payload)
        
        // Refresh parent to show new item
        // Ideally we would optimistically update the tree, but for now specific Refresh or Re-fetch is safer
        refreshParent(type, parentId)

    } catch (e) {
        console.error(e)
        // Show snackbar error
    }
}

const refreshParent = (createdType, parentId) => {
    if (createdType === 'Medium') {
        fetchMediums()
    } else {
        // Find the parent item in the tree and trigger a re-fetch of its children
        // This is a bit complex with deeply nested data. 
        // Simpler approach: If we know the hierarchy, we can traverse.
        // Or simpler: Just re-fetch the children of the parent if it's expanded.
        // We'll lean on the user clicking "Refresh" or re-expanding for now, 
        // OR we can force a reload of the parent node if we have reference to it.
        // Since we don't have deeply reactive references easily accessible by ID map,
        // we might just trigger fetchChildren(parentNode, parentType).
        
        // Let's implement a 'reloadChildren' function if we can find the parent.
        // For MVP, basic state refresh:
        // Attempt to find parent in tree.
        const parent = findItemInTree(mediums.value, parentId)
        if (parent) {
             const parentTypeMap = {
                'Course': 'Medium',
                'Grade': 'Course',
                'Module': 'Grade',
                'Topic': 'Module',
                'Subtopic': 'Topic'
            }
            const parentType = parentTypeMap[createdType]
            fetchChildren(parent, parentType)
        }
    }
}

const findItemInTree = (list, id) => {
    for (const item of list) {
        if (item.id === id) return item
        if (item.children) {
            const found = findItemInTree(item.children, id)
            if (found) return found
        }
    }
    return null
}

const getItemName = (item) => {
    return item.name || item.title || item.grade_label
}

const fetchMediums = async () => {
    loading.mediums = true
    try {
        const res = await axios.get('/curriculum/medium')
        // Add reactive properties
        mediums.value = res.data.map(m => ({ ...m, children: [], loading: false, expanded: false }))
    } catch (e) {
        console.error(e)
    } finally {
        loading.mediums = false
    }
}

const selectItem = (item, type) => {
    selectedItem.value = { item, type }
}

const toggleExpand = (item, type) => {
    item.expanded = !item.expanded
    if (item.expanded) {
        fetchChildren(item, type)
    }
}

const fetchChildren = async (item, type) => {
    item.loading = true
    try {
        let endpoint = ''
        if (type === 'Medium') endpoint = `/curriculum/medium/${item.id}/courses`
        else if (type === 'Course') endpoint = `/curriculum/course/${item.id}/grades`
        else if (type === 'Grade') endpoint = `/curriculum/grade/${item.id}/modules`
        else if (type === 'Module') endpoint = `/curriculum/module/${item.id}/topics`
        else if (type === 'Topic') endpoint = `/curriculum/topic/${item.id}/subtopics`
        
        if (endpoint) {
            const res = await axios.get(endpoint)
             item.children = res.data.map(c => ({ ...c, children: [], loading: false, expanded: false }))
        }
    } catch (e) {
        console.error(e)
    } finally {
        item.loading = false
    }
}

onMounted(() => {
    fetchMediums()
})
</script>
