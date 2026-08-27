package com.example.a3_1_mod2_c1

data class ChatMessage(
    val content: String,
    val isUser: Boolean,
    val intent: String = "",
    val confidence: Double = 0.0
)