<template>
  <v-dialog v-model="dialog" max-width="500px">
    <v-card>
      <v-card-title>
        <span class="text-h5">Add {{ entityType }}</span>
      </v-card-title>

      <v-card-text>
        <v-container>
          <v-row>
            <v-col cols="12">
              <v-text-field
                v-model="formData.name"
                :label="nameLabel"
                required
              ></v-text-field>
            </v-col>
            <!-- Additional fields based on type -->
            <v-col cols="12" v-if="entityType === 'Medium'">
                <v-select
                  v-model="formData.board"
                  :items="['CBSE', 'ICSE', 'State']"
                  label="Board"
                ></v-select>
            </v-col>
            <v-col cols="12" v-if="['Module', 'Topic', 'Subtopic'].includes(entityType)">
                 <v-text-field
                v-model.number="formData.order_index"
                label="Order Index"
                type="number"
              ></v-text-field>
            </v-col>
          </v-row>
        </v-container>
      </v-card-text>

      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn color="blue-darken-1" variant="text" @click="close">Cancel</v-btn>
        <v-btn color="blue-darken-1" variant="text" @click="save">Save</v-btn>
      </v-card-actions>
    </v-card>
  </v-dialog>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
  modelValue: Boolean,
  type: String, // Medium, Course, Grade, etc.
  parentId: String // ID of parent entity
})

const emit = defineEmits(['update:modelValue', 'save'])

const dialog = computed({
  get: () => props.modelValue,
  set: (val) => emit('update:modelValue', val)
})

const entityType = computed(() => props.type)
const nameLabel = computed(() => {
    if (['Module', 'Topic', 'Subtopic'].includes(props.type)) return 'Title'
    if (props.type === 'Grade') return 'Grade Label'
    return 'Name'
})

const formData = ref({
    name: '',
    board: '',
    order_index: 0
})

watch(() => props.modelValue, (val) => {
    if (val) {
        // Reset form on open
        formData.value = { name: '', board: '', order_index: 0 }
    }
})

const close = () => {
  dialog.value = false
}

const save = () => {
  emit('save', { ...formData.value, parentId: props.parentId, type: props.type })
  close()
}
</script>
