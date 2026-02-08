<template>
  <v-app>
    <v-navigation-drawer v-model="drawer" app>
      <v-list>
        <v-list-item
          prepend-avatar="https://randomuser.me/api/portraits/lego/1.jpg"
          :title="user?.name || 'User'"
          :subtitle="user?.role || 'Guest'"
        ></v-list-item>
      </v-list>

      <v-divider></v-divider>

      <v-list density="compact" nav>
        <v-list-item prepend-icon="mdi-view-dashboard" title="Dashboard" to="/dashboard"></v-list-item>
        
        <v-list-item 
          v-if="['admin', 'creator'].includes(role)"
          prepend-icon="mdi-school" 
          title="Curriculum" 
          to="/curriculum"
        ></v-list-item>
        
        <v-list-item 
          v-if="['admin', 'creator'].includes(role)"
          prepend-icon="mdi-book-open-page-variant" 
          title="Lesson Builder" 
          to="/lessons"
        ></v-list-item>
        
        <v-list-item 
          v-if="['admin', 'creator'].includes(role)"
          prepend-icon="mdi-microphone" 
          title="Audio & Cards" 
          to="/cards"
        ></v-list-item>

        <v-list-item 
          v-if="['admin', 'publisher', 'reviewer'].includes(role)"
          prepend-icon="mdi-publish" 
          title="Review & Publish" 
          to="/publishing"
        ></v-list-item>

        <v-list-item 
          v-if="['admin', 'operator'].includes(role)"
          prepend-icon="mdi-sd" 
          title="Device Manager" 
          to="/device"
        ></v-list-item>
        
        <v-list-item 
          v-if="['admin'].includes(role)"
          prepend-icon="mdi-account-group" 
          title="Users" 
          to="/users"
        ></v-list-item>
      </v-list>
      
      <template v-slot:append>
        <div class="pa-2">
          <v-btn block color="error" @click="logout">
            Logout
          </v-btn>
        </div>
      </template>
    </v-navigation-drawer>

    <v-app-bar app color="primary" density="compact">
      <v-app-bar-nav-icon @click="drawer = !drawer"></v-app-bar-nav-icon>
      <v-app-bar-title>GoPub</v-app-bar-title>
    </v-app-bar>

    <v-main>
      <v-container fluid>
        <router-view></router-view>
      </v-container>
    </v-main>
  </v-app>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { storeToRefs } from 'pinia'

const drawer = ref(true)
const authStore = useAuthStore()
const { user } = storeToRefs(authStore)

const role = computed(() => user.value?.role || 'guest')

const logout = () => {
  authStore.logout()
}
</script>
