<script lang="ts">
  import { onMount } from 'svelte';
  import { writable } from 'svelte/store';
  
  interface Message {
    id: string;
    content: string;
    type: 'user' | 'assistant';
    image?: string;
    timestamp: Date;
  }

  let messages = writable<Message[]>([]);
  let input = '';
  let fileInput: HTMLInputElement;
  let chatContainer: HTMLElement;
  let isLoading = false;
  let selectedImage: string | null = null;

  // 初始化欢迎消息
  onMount(() => {
    messages.set([{
      id: '1',
      content: '你好！我是你的AI学习助手。你可以向我提问学习相关的问题，也可以上传题目图片让我帮你解答。😊',
      type: 'assistant',
      timestamp: new Date()
    }]);
  });

  // 滚动到底部
  function scrollToBottom() {
    if (chatContainer) {
      setTimeout(() => {
        chatContainer.scrollTop = chatContainer.scrollHeight;
      }, 100);
    }
  }

  // 发送消息
  async function sendMessage() {
    if (!input.trim() && !selectedImage) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      content: input.trim(),
      type: 'user',
      image: selectedImage || undefined,
      timestamp: new Date()
    };

    messages.update(msgs => [...msgs, userMessage]);
    
    const currentInput = input;
    const currentImage = selectedImage;
    input = '';
    selectedImage = null;
    isLoading = true;
    
    scrollToBottom();

    try {
      // 模拟AI回复（后续替换为真实API调用）
      await simulateAIResponse(currentInput, currentImage);
    } catch (error) {
      console.error('发送消息失败:', error);
      const errorMessage: Message = {
        id: Date.now().toString(),
        content: '抱歉，发生了错误，请稍后再试。',
        type: 'assistant',
        timestamp: new Date()
      };
      messages.update(msgs => [...msgs, errorMessage]);
    } finally {
      isLoading = false;
      scrollToBottom();
    }
  }

  // 模拟AI流式回复
  async function simulateAIResponse(userInput: string, image?: string | null) {
    const responses = [
      '我理解你的问题。让我为你详细解答...',
      '根据你提供的内容，我可以给出以下分析：',
      '这是一个很好的问题！我建议你可以这样思考：',
      '从学习的角度来看，这个问题涉及到几个重要概念...'
    ];

    let aiResponse = '';
    
    if (image) {
      aiResponse = '我看到你上传了一张图片。让我分析一下这道题目...\n\n';
    }
    
    const randomResponse = responses[Math.floor(Math.random() * responses.length)];
    aiResponse += randomResponse + '\n\n';
    
    if (userInput.includes('数学') || userInput.includes('题')) {
      aiResponse += '这道题可以通过以下步骤解决：\n1. 分析题目条件\n2. 确定解题思路\n3. 列出计算过程\n4. 验证答案合理性';
    } else {
      aiResponse += '建议你可以：\n• 先理解基础概念\n• 多做相关练习\n• 总结解题规律\n• 如有疑问随时问我';
    }

    const aiMessage: Message = {
      id: Date.now().toString(),
      content: '',
      type: 'assistant',
      timestamp: new Date()
    };

    messages.update(msgs => [...msgs, aiMessage]);

    // 模拟流式输出
    for (let i = 0; i <= aiResponse.length; i++) {
      await new Promise(resolve => setTimeout(resolve, 30));
      messages.update(msgs => {
        const lastMsg = msgs[msgs.length - 1];
        if (lastMsg.type === 'assistant') {
          lastMsg.content = aiResponse.slice(0, i);
        }
        return [...msgs];
      });
      scrollToBottom();
    }
  }

  // 处理图片上传
  function handleImageUpload(event: Event) {
    const file = (event.target as HTMLInputElement).files?.[0];
    if (file && file.type.startsWith('image/')) {
      const reader = new FileReader();
      reader.onload = (e) => {
        selectedImage = e.target?.result as string;
      };
      reader.readAsDataURL(file);
    }
  }

  // 移除选中的图片
  function removeImage() {
    selectedImage = null;
    if (fileInput) fileInput.value = '';
  }

  // 处理键盘事件
  function handleKeydown(event: KeyboardEvent) {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      sendMessage();
    }
  }

  // 快捷操作
  function addToPlan(messageContent: string) {
    alert('已添加到学习计划！（功能开发中）');
  }

  function createDiagnosis(messageContent: string) {
    alert('正在生成诊断报告...（功能开发中）');
  }
</script>

<svelte:head>
  <title>AI学习助手 - 智能问答</title>
</svelte:head>

<div class="flex flex-col h-screen bg-gray-50">
  <!-- 头部标题 -->
  <div class="bg-white shadow-sm border-b border-gray-200 p-4">
    <div class="max-w-4xl mx-auto">
      <h1 class="text-2xl font-bold text-gray-900 flex items-center gap-2">
        🤖 AI学习助手
        <span class="text-sm font-normal text-gray-500">- 随时为你答疑解惑</span>
      </h1>
    </div>
  </div>

  <!-- 聊天消息区域 -->
  <div class="flex-1 overflow-hidden">
    <div 
      bind:this={chatContainer}
      class="h-full overflow-y-auto p-4 scroll-smooth"
    >
      <div class="max-w-4xl mx-auto space-y-4">
        {#each $messages as message (message.id)}
          <div class="flex {message.type === 'user' ? 'justify-end' : 'justify-start'}">
            <div class="max-w-[80%] {message.type === 'user' ? 'order-2' : 'order-1'}">
              <!-- 消息气泡 -->
              <div class="
                {message.type === 'user' 
                  ? 'bg-blue-500 text-white' 
                  : 'bg-white text-gray-900 shadow-sm border border-gray-200'
                } 
                rounded-2xl px-4 py-3 {message.type === 'user' ? 'rounded-br-md' : 'rounded-bl-md'}
              ">
                {#if message.image}
                  <img src={message.image} alt="上传的图片" class="rounded-lg mb-2 max-w-full h-auto" />
                {/if}
                <div class="whitespace-pre-wrap text-sm leading-relaxed">
                  {message.content}
                </div>
                
                {#if message.type === 'assistant' && message.content}
                  <!-- AI消息的功能按钮 -->
                  <div class="flex gap-2 mt-3 pt-2 border-t border-gray-100">
                    <button 
                      on:click={() => addToPlan(message.content)}
                      class="text-xs bg-blue-50 text-blue-600 px-2 py-1 rounded-full hover:bg-blue-100 transition-colors"
                    >
                      📅 加入计划
                    </button>
                    <button 
                      on:click={() => createDiagnosis(message.content)}
                      class="text-xs bg-green-50 text-green-600 px-2 py-1 rounded-full hover:bg-green-100 transition-colors"
                    >
                      📊 生成诊断
                    </button>
                  </div>
                {/if}
              </div>
              
              <!-- 头像和时间 -->
              <div class="flex items-center gap-2 mt-1 {message.type === 'user' ? 'justify-end' : 'justify-start'}">
                <div class="
                  w-6 h-6 rounded-full flex items-center justify-center text-xs
                  {message.type === 'user' ? 'bg-blue-500 text-white' : 'bg-green-500 text-white'}
                ">
                  {message.type === 'user' ? '👤' : '🤖'}
                </div>
                <span class="text-xs text-gray-500">
                  {message.timestamp.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })}
                </span>
              </div>
            </div>
          </div>
        {/each}

        <!-- 加载状态 -->
        {#if isLoading}
          <div class="flex justify-start">
            <div class="bg-white shadow-sm border border-gray-200 rounded-2xl rounded-bl-md px-4 py-3">
              <div class="flex items-center gap-2 text-gray-500">
                <div class="animate-spin h-4 w-4 border-2 border-blue-500 border-t-transparent rounded-full"></div>
                AI正在思考中...
              </div>
            </div>
          </div>
        {/if}
      </div>
    </div>
  </div>

  <!-- 输入区域 -->
  <div class="bg-white border-t border-gray-200 p-4">
    <div class="max-w-4xl mx-auto">
      <!-- 图片预览 -->
      {#if selectedImage}
        <div class="mb-4 relative inline-block">
          <img src={selectedImage} alt="预览" class="max-w-32 h-auto rounded-lg border border-gray-200" />
          <button 
            on:click={removeImage}
            class="absolute -top-2 -right-2 bg-red-500 text-white rounded-full w-6 h-6 flex items-center justify-center text-xs hover:bg-red-600"
          >
            ×
          </button>
        </div>
      {/if}

      <div class="flex gap-3 items-end">
        <!-- 图片上传按钮 -->
        <label for="image-upload" class="cursor-pointer">
          <div class="w-10 h-10 bg-gray-100 hover:bg-gray-200 rounded-lg flex items-center justify-center transition-colors">
            📷
          </div>
        </label>
        <input 
          id="image-upload"
          type="file" 
          accept="image/*" 
          class="hidden" 
          bind:this={fileInput}
          on:change={handleImageUpload}
        />

        <!-- 文本输入框 -->
        <div class="flex-1">
          <textarea
            bind:value={input}
            on:keydown={handleKeydown}
            placeholder="输入你的问题，或上传题目图片..."
            class="w-full p-3 border border-gray-300 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
            rows="2"
            disabled={isLoading}
          ></textarea>
        </div>

        <!-- 发送按钮 -->
        <button
          on:click={sendMessage}
          disabled={isLoading || (!input.trim() && !selectedImage)}
          class="w-10 h-10 bg-blue-500 hover:bg-blue-600 disabled:bg-gray-300 text-white rounded-lg flex items-center justify-center transition-colors disabled:cursor-not-allowed"
        >
          {#if isLoading}
            <div class="animate-spin h-4 w-4 border-2 border-white border-t-transparent rounded-full"></div>
          {:else}
            🚀
          {/if}
        </button>
      </div>

      <!-- 快捷提示 -->
      <div class="mt-3 flex flex-wrap gap-2">
        {#each ['解释这道数学题', '帮我分析错题原因', '推荐相关练习', '制定学习计划'] as suggestion}
          <button 
            on:click={() => { input = suggestion; }}
            class="text-xs bg-gray-100 hover:bg-gray-200 text-gray-700 px-3 py-1 rounded-full transition-colors"
            disabled={isLoading}
          >
            {suggestion}
          </button>
        {/each}
      </div>
    </div>
  </div>
</div>

<style>
  /* 滚动条样式 */
  :global(.overflow-y-auto::-webkit-scrollbar) {
    width: 6px;
  }
  
  :global(.overflow-y-auto::-webkit-scrollbar-track) {
    background: #f1f5f9;
  }
  
  :global(.overflow-y-auto::-webkit-scrollbar-thumb) {
    background: #cbd5e1;
    border-radius: 3px;
  }
  
  :global(.overflow-y-auto::-webkit-scrollbar-thumb:hover) {
    background: #94a3b8;
  }
</style>