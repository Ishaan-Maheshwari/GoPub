<template>
  <v-container fluid class="fill-height pa-0">
    <v-row class="fill-height ma-0">
      <!-- Left Pane: Lesson Editor -->
      <v-col cols="12" md="8" class="d-flex flex-column pa-0">
        <!-- Lesson Header (Metadata) -->
        <v-toolbar color="white" density="comfortable" class="border-b px-2">
           <v-bt icon="mdi-arrow-left" @click="$router.back()"></v-bt>
           <v-toolbar-title>
             <v-text-field
                v-model="lesson.title"
                label="Lesson Title"
                variant="plain"
                hide-details
                density="compact"
                class="text-h6"
             ></v-text-field>
           </v-toolbar-title>
           <v-spacer></v-spacer>
           <v-chip size="small" class="mr-2">{{ lesson.status }}</v-chip>
           <v-btn color="primary" @click="saveLesson" :loading="saving">Save</v-btn>
        </v-toolbar>

        <!-- Lesson Content (Cards Sequence) -->
        <div class="flex-grow-1 bg-grey-lighten-4 pa-4 overflow-y-auto">
            <div v-if="!lesson.id" class="text-center mt-10 text-grey">
                Save the lesson to start adding cards.
            </div>
            
            <div v-else-if="lesson.cards.length === 0" class="text-center mt-10 text-grey">
                No cards in this lesson. Drag or add cards from the right.
            </div>

            <v-list v-else bg-color="transparent">
                <v-card v-for="(card, index) in lesson.cards" :key="card.id" class="mb-2" border flat>
                    <v-card-text class="d-flex align-center py-2 h-100">
                        <div class="mr-4 text-grey font-weight-bold">{{ index + 1 }}</div>
                        <v-icon icon="mdi-card-text-outline" class="mr-4"></v-icon>
                        <div>
                            <div class="text-subtitle-2">{{ card.label || 'Untitled Card' }}</div>
                            <div class="text-caption text-grey">RFID: {{ card.rfid_uid }} | Type: {{ card.card_type }}</div>
                        </div>
                        <v-spacer></v-spacer>
                        <v-btn icon="mdi-music-note" size="small" variant="text" color="primary" @click="openAudioMapping(card)"></v-btn>
                        <v-btn icon="mdi-delete" size="small" variant="text" color="error" @click="removeCard(card)"></v-btn>
                    </v-card-text>
                </v-card>
            </v-list>
        </div>
      </v-col>

      <!-- Right Pane: Card Picker -->
      <v-col cols="12" md="4" class="border-s d-flex flex-column pa-0 bg-white">
        <v-toolbar density="compact" title="Card Library">
             <template v-slot:append>
                <v-btn icon="mdi-plus" title="Create New Card" @click="createCardDialog = true"></v-btn>
             </template>
        </v-toolbar>
        
        <div class="px-2 py-2 border-b">
            <v-text-field
                v-model="searchQuery"
                prepend-inner-icon="mdi-magnify"
                label="Search Cards"
                density="compact"
                hide-details
                variant="outlined"
            ></v-text-field>
        </div>

        <div class="flex-grow-1 overflow-y-auto">
            <v-list>
                <v-list-item
                    v-for="card in filteredCards"
                    :key="card.id"
                    :title="card.label || card.rfid_uid"
                    :subtitle="card.card_type"
                >
                    <template v-slot:append>
                        <v-btn 
                            icon="mdi-arrow-left" 
                            size="small" 
                            variant="tonal" 
                            color="primary" 
                            @click="addCard(card)"
                            :disabled="!lesson.id"
                        ></v-btn>
                    </template>
                </v-list-item>
            </v-list>
        </div>
      </v-col>
    </v-row>
    
    <!-- Create Card Dialog -->
    <v-dialog v-model="createCardDialog" max-width="400">
        <v-card>
            <v-card-title>Create New Card</v-card-title>
            <v-card-text>
                <v-text-field v-model="newCard.rfid_uid" label="RFID UID" required></v-text-field>
                <v-text-field v-model="newCard.label" label="Label"></v-text-field>
                <v-select v-model="newCard.card_type" :items="['standard', 'special']" label="Type"></v-select>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                 <v-btn variant="text" @click="createCardDialog = false">Cancel</v-btn>
                 <v-btn color="primary" @click="createCard" :loading="creatingCard">Create</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>

    <!-- Audio Mapping Dialog -->
    <v-dialog v-model="audioMappingDialog" max-width="600">
        <v-card>
            <v-card-title>Map Audio to Buttons</v-card-title>
            <v-card-subtitle>Card: {{ mappingCard?.label }}</v-card-subtitle>
            <v-card-text>
                <v-list>
                    <v-list-item v-for="btn in buttons" :key="btn.id">
                        <template v-slot:prepend>
                            <v-icon :icon="btn.icon"></v-icon>
                        </template>
                        <v-list-item-title>{{ btn.name }}</v-list-item-title>
                        
                        <div class="mt-2">
                            <v-autocomplete
                                v-model="currentMappings[btn.id]"
                                :items="audioAssets"
                                item-title="filename"
                                item-value="id"
                                label="Select Audio"
                                density="compact"
                                clearable
                                @update:modelValue="(val) => saveMapping(btn.id, val)"
                            ></v-autocomplete>
                        </div>
                    </v-list-item>
                </v-list>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn color="primary" @click="audioMappingDialog = false">Done</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { ref, onMounted, computed, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from '@/plugins/axios'

const route = useRoute()
const router = useRouter()

const lesson = ref({
    title: 'New Lesson',
    status: 'draft',
    subtopic_id: route.query.subtopic_id,
    cards: []
})
const availableCards = ref([])
const buttons = ref([])
const audioAssets = ref([])
const searchQuery = ref('')
const saving = ref(false)
const createCardDialog = ref(false)
const creatingCard = ref(false)
const newCard = reactive({ rfid_uid: '', label: '', card_type: 'standard' })

// Audio Mapping State
const audioMappingDialog = ref(false)
const mappingCard = ref(null)
const currentMappings = ref({}) // button_id -> audio_id

const filteredCards = computed(() => {
    if (!searchQuery.value) return availableCards.value
    const q = searchQuery.value.toLowerCase()
    return availableCards.value.filter(c => 
        (c.label && c.label.toLowerCase().includes(q)) || 
        c.rfid_uid.toLowerCase().includes(q)
    )
})

const fetchLesson = async () => {
    if (route.params.id) {
        try {
            const res = await axios.get(`/lesson/${route.params.id}`)
            lesson.value = res.data
        } catch (e) {
            console.error(e)
        }
    }
}

const fetchCards = async () => {
    try {
        const res = await axios.get('/card')
        availableCards.value = res.data
    } catch (e) {
        console.error(e)
    }
}

const fetchButtons = async () => {
    try {
        const res = await axios.get('/button')
        buttons.value = res.data
    } catch (e) {
        console.error(e)
    }
}

const fetchAudio = async () => {
    try {
        const res = await axios.get('/audio')
        // Transform for autocomplete
        audioAssets.value = res.data.map(a => ({
            ...a,
            filename: a.file_path.split('/').pop()
        }))
    } catch (e) {
        console.error(e)
    }
}

const saveLesson = async () => {
    saving.value = true
    try {
        if (lesson.value.id) {
            await axios.put(`/lesson/${lesson.value.id}`, lesson.value)
        } else {
            const res = await axios.post('/lesson', lesson.value)
            lesson.value.id = res.data.id
            router.replace({ name: 'LessonEditor', params: { id: res.data.id } })
        }
    } catch (e) {
        console.error(e)
    } finally {
        saving.value = false
    }
}

const addCard = async (card) => {
    // Add to backend
    const position = lesson.value.cards.length
    try {
        await axios.post(`/lesson/${lesson.value.id}/assign_card`, {
            card_id: card.id,
            position_index: position
        })
        // Update local state
        lesson.value.cards.push(card)
    } catch (e) {
        console.error(e)
    }
}

const removeCard = async (card) => {
    try {
        await axios.delete(`/lesson/${lesson.value.id}/card/${card.id}`)
        lesson.value.cards = lesson.value.cards.filter(c => c.id !== card.id)
    } catch (e) {
        console.error(e)
    }
}

const createCard = async () => {
    creatingCard.value = true
    try {
        const res = await axios.post('/card', newCard)
        availableCards.value.push({ ...newCard, id: res.data.id })
        createCardDialog.value = false
        newCard.rfid_uid = ''
        newCard.label = ''
    } catch (e) {
        console.error(e)
    } finally {
        creatingCard.value = false
    }
}

const openAudioMapping = async (card) => {
    mappingCard.value = card
    currentMappings.value = {}
    
    // Fetch existing mappings
    try {
        const res = await axios.get(`/lesson/${lesson.value.id}/card/${card.id}/audio`)
        res.data.forEach(m => {
            currentMappings.value[m.button_id] = m.audio_id
        })
    } catch (e) {
        console.error(e)
    }
    
    audioMappingDialog.value = true
}

const saveMapping = async (buttonId, audioId) => {
    if (!audioId) return // Handle clear?
    
    try {
        await axios.post(`/card/${mappingCard.value.id}/button/${buttonId}/audio`, {
            lesson_id: lesson.value.id,
            audio_id: audioId
        })
    } catch (e) {
        console.error(e)
    }
}

onMounted(() => {
    fetchLesson()
    fetchCards()
    fetchButtons()
    fetchAudio()
})
</script>
