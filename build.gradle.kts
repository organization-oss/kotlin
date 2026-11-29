plugins {
    kotlin("jvm") version "2.0.21"
}

group = "com.gardusigustavo"
version = file("VERSION").readText().trim()

kotlin {
    jvmToolchain(21)
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation("org.junit.jupiter:junit-jupiter:5.11.0")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher")
}

tasks.test {
    useJUnitPlatform()
}
