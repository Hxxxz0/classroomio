<script lang="ts">
  import { onMount } from 'svelte';
  import { writable } from 'svelte/store';

  interface Task {
    id: string;
    title: string;
    description: string;
    subject: string;
    estimatedTime: number; // 预计用时(分钟)
    status: 'pending' | 'in_progress' | 'completed';
    difficulty: 'easy' | 'medium' | 'hard';
    date: string; // YYYY-MM-DD
    score?: number; // 完成后的得分
    mood?: 'happy' | 'neutral' | 'frustrated'; // 完成后的情绪
  }

  let selectedDate = new Date().toISOString().split('T')[0];
  let tasks = writable<Task[]>([]);
  let showCheckInModal = false;
  let currentTask: Task | null = null;
  let checkInScore = 5;
  let checkInMood: 'happy' | 'neutral' | 'frustrated' = 'happy';
  let checkInNotes = '';

  // 模拟任务数据
  const generateTasks = (date: string): Task[] => {
    const today = new Date().toISOString().split('T')[0];
    const subjects = ['数学', '语文', '英语', '物理', '化学'];
    const difficulties: ('easy' | 'medium' | 'hard')[] = ['easy', 'medium', 'hard'];
    
    const taskTemplates = [
      { title: '函数基础练习', description: '完成一次函数和二次函数相关题目', subject: '数学', time: 30 },
      { title: '古诗词背诵', description: '背诵《静夜思》并理解诗意', subject: '语文', time: 20 },
      { title: '英语单词复习', description: '复习Unit 3的重点词汇', subject: '英语', time: 25 },
      { title: '电路基础', description: '学习串联和并联电路', subject: '物理', time: 40 },
      { title: '化学方程式', description: '掌握5个常见化学反应方程式', subject: '化学', time: 35 },
      { title: '几何证明题', description: '练习三角形全等证明', subject: '数学', time: 45 },
      { title: '作文写作', description: '写一篇关于春天的作文', subject: '语文', time: 50 },
      { title: '听力练习', description: '完成英语听力练习题', subject: '英语', time: 30 },
    ];

    return taskTemplates.slice(0, 5).map((template, index) => ({
      id: `${date}-${index}`,
      title: template.title,
      description: template.description,
      subject: template.subject,
      estimatedTime: template.time,
      status: date < today ? 'completed' : date === today && index < 2 ? 'in_progress' : 'pending',
      difficulty: difficulties[index % 3],
      date,
      score: date < today ? Math.floor(Math.random() * 3) + 8 : undefined,
      mood: date < today ? (['happy', 'neutral', 'frustrated'] as const)[Math.floor(Math.random() * 3)] : undefined
    }));
  };

  // 生成日期选项（今天前后7天）
  function getDateOptions() {
    const options = [];
    const today = new Date();
    
    for (let i = -3; i <= 7; i++) {
      const date = new Date(today);
      date.setDate(today.getDate() + i);
      const dateStr = date.toISOString().split('T')[0];
      const isToday = i === 0;
      const isPast = i < 0;
      const label = isToday ? '今天' : isPast ? `${Math.abs(i)}天前` : `${i}天后`;
      
      options.push({
        value: dateStr,
        label: `${date.getMonth() + 1}/${date.getDate()} (${label})`,
        isToday,
        isPast
      });
    }
    
    return options;
  }

  // 加载选定日期的任务
  function loadTasks() {
    const newTasks = generateTasks(selectedDate);
    tasks.set(newTasks);
  }

  // 开始任务
  function startTask(taskId: string) {
    tasks.update(taskList => 
      taskList.map(task => 
        task.id === taskId ? { ...task, status: 'in_progress' } : task
      )
    );
  }

  // 完成任务（打开打卡弹窗）
  function completeTask(task: Task) {
    currentTask = task;
    showCheckInModal = true;
    checkInScore = 5;
    checkInMood = 'happy';
    checkInNotes = '';
  }

  // 提交打卡
  function submitCheckIn() {
    if (!currentTask) return;

    tasks.update(taskList => 
      taskList.map(task => 
        task.id === currentTask!.id 
          ? { 
              ...task, 
              status: 'completed', 
              score: checkInScore, 
              mood: checkInMood 
            } 
          : task
      )
    );

    showCheckInModal = false;
    currentTask = null;
    
    // 显示完成提示
    alert(`任务完成！得分：${checkInScore}/10，继续加油！🎉`);
  }

  // 获取任务状态样式
  function getTaskStatusStyle(status: Task['status']) {
    switch (status) {
      case 'completed':
        return 'bg-green-50 border-green-200 text-green-800';
      case 'in_progress':
        return 'bg-blue-50 border-blue-200 text-blue-800';
      default:
        return 'bg-gray-50 border-gray-200 text-gray-600';
    }
  }

  // 获取难度样式
  function getDifficultyStyle(difficulty: Task['difficulty']) {
    switch (difficulty) {
      case 'hard':
        return 'bg-red-100 text-red-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      default:
        return 'bg-green-100 text-green-800';
    }
  }

  // 获取情绪图标
  function getMoodIcon(mood?: Task['mood']) {
    switch (mood) {
      case 'happy': return '😊';
      case 'neutral': return '😐';
      case 'frustrated': return '😓';
      default: return '';
    }
  }

  // 计算统计数据
  $: stats = $tasks.reduce((acc, task) => {
    acc.total++;
    if (task.status === 'completed') acc.completed++;
    if (task.status === 'in_progress') acc.inProgress++;
    acc.totalTime += task.estimatedTime;
    return acc;
  }, { total: 0, completed: 0, inProgress: 0, totalTime: 0 });

  onMount(() => {
    loadTasks();
  });

  // 监听日期变化
  $: if (selectedDate) {
    loadTasks();
  }
</script>

<svelte:head>
  <title>个性化学习计划</title>
</svelte:head>

<div class="min-h-screen bg-gray-50 py-6">
  <div class="max-w-4xl mx-auto px-4">
    <!-- 页面标题 -->
    <div class="mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">📅 个性化学习计划</h1>
      <p class="text-gray-600">基于AI分析为你量身定制的学习任务，坚持打卡，见证成长！</p>
    </div>

    <!-- 日期选择器和统计 -->
    <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <!-- 日期选择 -->
        <div class="flex items-center gap-3">
          <label for="date-select" class="text-sm font-medium text-gray-700">选择日期：</label>
          <select 
            id="date-select"
            bind:value={selectedDate}
            class="border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            {#each getDateOptions() as option}
              <option value={option.value} class={option.isToday ? 'font-bold' : ''}>
                {option.label}
              </option>
            {/each}
          </select>
        </div>

        <!-- 统计信息 -->
        <div class="flex gap-6 text-sm">
          <div class="text-center">
            <div class="text-2xl font-bold text-blue-600">{stats.completed}</div>
            <div class="text-gray-500">已完成</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-orange-600">{stats.inProgress}</div>
            <div class="text-gray-500">进行中</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-gray-600">{stats.total}</div>
            <div class="text-gray-500">总任务</div>
          </div>
          <div class="text-center">
            <div class="text-2xl font-bold text-purple-600">{stats.totalTime}</div>
            <div class="text-gray-500">总时长(分)</div>
          </div>
        </div>
      </div>

      <!-- 进度条 -->
      <div class="mt-4">
        <div class="flex justify-between text-sm text-gray-600 mb-1">
          <span>今日进度</span>
          <span>{stats.completed}/{stats.total}</span>
        </div>
        <div class="w-full bg-gray-200 rounded-full h-2">
          <div 
            class="bg-gradient-to-r from-blue-500 to-purple-600 h-2 rounded-full transition-all duration-500"
            style="width: {stats.total ? (stats.completed / stats.total) * 100 : 0}%"
          ></div>
        </div>
      </div>
    </div>

    <!-- 任务列表 -->
    <div class="space-y-4">
      {#each $tasks as task (task.id)}
        <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 transition-all duration-200 hover:shadow-md">
          <div class="flex items-start gap-4">
            <!-- 任务状态图标 -->
            <div class="flex-shrink-0 mt-1">
              {#if task.status === 'completed'}
                <div class="w-6 h-6 bg-green-500 rounded-full flex items-center justify-center text-white text-sm">
                  ✓
                </div>
              {:else if task.status === 'in_progress'}
                <div class="w-6 h-6 bg-blue-500 rounded-full flex items-center justify-center text-white text-sm">
                  ⟳
                </div>
              {:else}
                <div class="w-6 h-6 bg-gray-300 rounded-full flex items-center justify-center text-gray-600 text-sm">
                  ○
                </div>
              {/if}
            </div>

            <!-- 任务内容 -->
            <div class="flex-1 min-w-0">
              <div class="flex items-start justify-between gap-4">
                <div class="flex-1">
                  <h3 class="text-lg font-semibold text-gray-900 mb-1">{task.title}</h3>
                  <p class="text-gray-600 text-sm mb-3">{task.description}</p>
                  
                  <!-- 任务标签 -->
                  <div class="flex flex-wrap gap-2 mb-3">
                    <span class="px-2 py-1 text-xs font-medium bg-indigo-100 text-indigo-800 rounded-full">
                      {task.subject}
                    </span>
                    <span class="px-2 py-1 text-xs font-medium {getDifficultyStyle(task.difficulty)} rounded-full">
                      {task.difficulty === 'easy' ? '简单' : task.difficulty === 'medium' ? '中等' : '困难'}
                    </span>
                    <span class="px-2 py-1 text-xs font-medium bg-gray-100 text-gray-800 rounded-full">
                      ⏱ {task.estimatedTime}分钟
                    </span>
                    {#if task.score}
                      <span class="px-2 py-1 text-xs font-medium bg-yellow-100 text-yellow-800 rounded-full">
                        ⭐ {task.score}/10
                      </span>
                    {/if}
                    {#if task.mood}
                      <span class="text-lg">{getMoodIcon(task.mood)}</span>
                    {/if}
                  </div>

                  <!-- 状态标签 -->
                  <div class="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium {getTaskStatusStyle(task.status)}">
                    {task.status === 'completed' ? '✅ 已完成' : task.status === 'in_progress' ? '🔄 进行中' : '⏸ 待开始'}
                  </div>
                </div>

                <!-- 操作按钮 -->
                <div class="flex flex-col gap-2">
                  {#if task.status === 'pending'}
                    <button
                      on:click={() => startTask(task.id)}
                      class="px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white text-sm font-medium rounded-lg transition-colors"
                    >
                      开始学习
                    </button>
                  {:else if task.status === 'in_progress'}
                    <button
                      on:click={() => completeTask(task)}
                      class="px-4 py-2 bg-green-500 hover:bg-green-600 text-white text-sm font-medium rounded-lg transition-colors"
                    >
                      完成打卡
                    </button>
                  {:else}
                    <div class="text-green-600 text-sm font-medium flex items-center gap-1">
                      ✓ 已完成
                    </div>
                  {/if}
                </div>
              </div>
            </div>
          </div>
        </div>
      {/each}

      {#if $tasks.length === 0}
        <div class="text-center py-12">
          <div class="text-6xl mb-4">📚</div>
          <h3 class="text-lg font-medium text-gray-900 mb-2">暂无学习任务</h3>
          <p class="text-gray-500">AI正在为你生成个性化学习计划...</p>
        </div>
      {/if}
    </div>

    <!-- 计划来源说明 -->
    <div class="mt-8 bg-blue-50 rounded-xl p-6 border border-blue-200">
      <div class="flex items-start gap-3">
        <div class="text-blue-600 text-xl">🤖</div>
        <div>
          <h4 class="text-sm font-medium text-blue-900 mb-1">AI智能规划</h4>
          <p class="text-sm text-blue-700">
            本学习计划基于你的最新诊断报告和学习表现自动生成，每日更新。
            如需调整计划，可以在聊天界面向AI助手提出要求。
          </p>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- 打卡弹窗 -->
{#if showCheckInModal && currentTask}
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
    <div class="bg-white rounded-xl shadow-xl max-w-md w-full">
      <div class="p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4">
          🎉 完成任务打卡
        </h3>
        
        <div class="mb-6">
          <h4 class="text-sm font-medium text-gray-700 mb-2">任务：{currentTask.title}</h4>
          <p class="text-sm text-gray-600">{currentTask.description}</p>
        </div>

        <!-- 评分 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">
            学习效果评分 (1-10分)
          </label>
          <div class="flex gap-2">
            {#each Array(10) as _, i}
              <button
                on:click={() => checkInScore = i + 1}
                class="w-8 h-8 rounded-full border-2 transition-all text-sm font-medium
                  {checkInScore >= i + 1 
                    ? 'bg-yellow-400 border-yellow-400 text-white' 
                    : 'border-gray-300 text-gray-400 hover:border-yellow-300'
                  }"
              >
                {i + 1}
              </button>
            {/each}
          </div>
        </div>

        <!-- 心情 -->
        <div class="mb-6">
          <label class="block text-sm font-medium text-gray-700 mb-2">
            学习心情
          </label>
          <div class="flex gap-3">
            {#each [
              { value: 'happy', label: '开心', icon: '😊' },
              { value: 'neutral', label: '一般', icon: '😐' },
              { value: 'frustrated', label: '困难', icon: '😓' }
            ] as mood}
              <button
                on:click={() => checkInMood = mood.value}
                class="flex-1 p-3 rounded-lg border-2 transition-all text-center
                  {checkInMood === mood.value 
                    ? 'border-blue-500 bg-blue-50' 
                    : 'border-gray-200 hover:border-gray-300'
                  }"
              >
                <div class="text-2xl mb-1">{mood.icon}</div>
                <div class="text-sm font-medium">{mood.label}</div>
              </button>
            {/each}
          </div>
        </div>

        <!-- 学习笔记 -->
        <div class="mb-6">
          <label for="notes" class="block text-sm font-medium text-gray-700 mb-2">
            学习笔记 (可选)
          </label>
          <textarea
            id="notes"
            bind:value={checkInNotes}
            placeholder="记录学习心得、遇到的问题或收获..."
            class="w-full p-3 border border-gray-300 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-sm"
            rows="3"
          ></textarea>
        </div>

        <!-- 按钮 -->
        <div class="flex gap-3">
          <button
            on:click={() => showCheckInModal = false}
            class="flex-1 px-4 py-2 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors"
          >
            取消
          </button>
          <button
            on:click={submitCheckIn}
            class="flex-1 px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white rounded-lg transition-colors"
          >
            提交打卡
          </button>
        </div>
      </div>
    </div>
  </div>
{/if}