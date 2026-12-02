<script setup>
import Navbar from './components/Navbar.vue'
import HeroSection from './components/HeroSection.vue'
import MarqueeTicker from './components/MarqueeTicker.vue'
import AboutSection from './components/AboutSection.vue'
import RolesSection from './components/RolesSection.vue'
import EducationSection from './components/EducationSection.vue'
import ExperienceSection from './components/ExperienceSection.vue'
import SkillsSection from './components/SkillsSection.vue'
import WorkGallery from './components/WorkGallery.vue'
import ContactFooter from './components/ContactFooter.vue'
</script>

<template>
  <div class="grain min-h-screen bg-cream font-sans text-ink">
    <Navbar />

    <main class="relative z-10">
      <HeroSection />
      <MarqueeTicker />

      <AboutSection />
      <RolesSection />
      <EducationSection />
      <ExperienceSection />
      <SkillsSection />

      <WorkGallery />

      <ContactFooter />
    </main>
  </div>
</template>
