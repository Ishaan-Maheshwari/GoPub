<template>
  <v-container>
    <div class="d-flex align-center mb-4">
      <h1 class="text-h4">Audio Library</h1>
      <v-spacer></v-spacer>
      <v-btn color="primary" prepend-icon="mdi-upload" @click="uploadDialog = true">Upload Audio</v-btn>
    </div>

    <v-row>
       <v-col v-for="audio in audioAssets" :key="audio.id" cols="12" sm="6" md="4" lg="3">
         <v-card variant="outlined">
            <v-card-text class="d-flex flex-column align-center">
                 <v-icon icon="mdi-music-note" size="48" color="primary" class="mb-2"></v-icon>
                 <div class="text-subtitle-2 text-truncate w-100 text-center">{{ getFilename(audio.file_path) }}</div>
                 <v-chip size="x-small" density="compact" class="mt-1">{{ audio.language }}</v-chip>
            </v-card-text>
            <v-card-actions>
                <audio :src="getAudioUrl(audio.file_path)" controls style="width: 100%; height: 30px;"></audio>
            </v-card-actions>
         </v-card>
       </v-col>
    </v-row>

    <!-- Upload Dialog -->
    <v-dialog v-model="uploadDialog" max-width="500">
        <v-card>
            <v-card-title>Upload Audio</v-card-title>
            <v-card-text>
                <v-file-input
                    v-model="files"
                    label="Audio File"
                    accept="audio/*"
                    prepend-icon="mdi-microphone"
                    show-size
                ></v-file-input>
                
                <v-select
                    v-model="language"
                    :items="['en', 'hi', 'es', 'fr']"
                    label="Language"
                ></v-select>
            </v-card-text>
            <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn variant="text" @click="uploadDialog = false">Cancel</v-btn>
                <v-btn color="primary" @click="uploadFile" :loading="uploading" :disabled="!files">Upload</v-btn>
            </v-card-actions>
        </v-card>
    </v-dialog>
  </v-container>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from '@/plugins/axios'

const audioAssets = ref([])
const uploadDialog = ref(false)
const uploading = ref(false)
const files = ref(null)
const language = ref('en')

const fetchAudio = async () => {
    try {
        const res = await axios.get('/audio')
        audioAssets.value = res.data
    } catch (e) {
        console.error(e)
    }
}

const getFilename = (path) => {
    return path.split('/').pop()
}

const getAudioUrl = (path) => {
    // Should be absolute URL or relative to public
    // Backend returns 'static/audio/...'
    return `http://localhost:5000/${path}`
}

const uploadFile = async () => {
    if (!files.value) return
    
    uploading.value = true
    const formData = new FormData()
    formData.append('file', files.value)
    formData.append('language', language.value)
    
    try {
        await axios.post('/audio/upload', formData, {
            headers: {
                'Content-Type': 'multipart/form-data'
            }
        })
        uploadDialog.value = false
        files.value = null
        fetchAudio()
    } catch (e) {
        console.error(e)
        // Handle error
    } finally {
        uploading.value = false
    }
}

onMounted(() => {
    fetchAudio()
})
</script>
