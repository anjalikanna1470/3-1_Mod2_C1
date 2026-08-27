package com.example.a3_1_mod2_c1

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.EditText
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.launch

class FirstFragment : Fragment() {

    private lateinit var etMessage: EditText
    private lateinit var btnSend: Button
    private lateinit var tvChat: TextView
    private lateinit var chatScrollView: ScrollView

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {

        val view = inflater.inflate(
            R.layout.fragment_first,
            container,
            false
        )

        etMessage = view.findViewById(R.id.etMessage)
        btnSend = view.findViewById(R.id.btnSend)
        tvChat = view.findViewById(R.id.tvChat)
        chatScrollView = view.findViewById(R.id.chatScrollView)

        btnSend.setOnClickListener {
            sendMessage()
        }

        return view
    }

    private fun sendMessage() {

        val message = etMessage.text.toString().trim()

        if (message.isEmpty()) {
            Toast.makeText(
                requireContext(),
                "Please enter a message",
                Toast.LENGTH_SHORT
            ).show()
            return
        }

        tvChat.append("You: $message\n\n")

        etMessage.text.clear()

        btnSend.isEnabled = false

        lifecycleScope.launch {

            try {

                val response = RetrofitClient.api.sendMessage(
                    ChatRequest(message)
                )

                if (response.isSuccessful && response.body() != null) {

                    val result = response.body()!!

                    tvChat.append(
                        "Bot: ${result.message}\n\n"
                    )

                } else {

                    tvChat.append(
                        "Bot: Server Error ${response.code()}\n" +
                                "${response.errorBody()?.string()}\n\n"
                    )
                }

            } catch (e: Exception) {

                tvChat.append(
                    "Bot: ${e.message}\n\n"
                )

            } finally {

                btnSend.isEnabled = true

                chatScrollView.post {
                    chatScrollView.fullScroll(View.FOCUS_DOWN)
                }
            }
        }
    }
}