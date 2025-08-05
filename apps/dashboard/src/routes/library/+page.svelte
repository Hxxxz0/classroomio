<script lang="ts">
  import { onMount } from 'svelte';
  import { writable } from 'svelte/store';

  interface Resource {
    id: string;
    title: string;
    description: string;
    type: 'exercise' | 'video' | 'tutorial' | 'test';
    subject: string;
    difficulty: 'easy' | 'medium' | 'hard';
    tags: string[];
    matchReason: string;
    url?: string;
    thumbnail?: string;
    duration?: number; // 分钟
    rating: number; // 1-5
    views: number;
    isBookmarked: boolean;
    source: string;
  }

  let resources = writable<Resource[]>([]);
  let filteredResources = writable<Resource[]>([]);
  let searchQuery = '';
  let selectedType = 'all';
  let selectedSubject = 'all';
  let selectedDifficulty = 'all';
  let isLoading = false;

  // 资源类型选项
  const resourceTypes = [
    { value: 'all', label: '全部', icon: '📚' },
    { value: 'exercise', label: '练习题', icon: '✏️' },
    { value: 'video', label: '视频', icon: '🎥' },
    { value: 'tutorial', label: '教程', icon: '📖' },
    { value: 'test', label: '测试', icon: '📝' }
  ];

  // 学科选项
  const subjects = [
    { value: 'all', label: '全部学科' },
    { value: '数学', label: '数学' },
    { value: '语文', label: '语文' },
    { value: '英语', label: '英语' },
    { value: '物理', label: '物理' },
    { value: '化学', label: '化学' },
    { value: '生物', label: '生物' },
    { value: '历史', label: '历史' },
    { value: '地理', label: '地理' }
  ];

  // 难度选项
  const difficulties = [
    { value: 'all', label: '全部难度' },
    { value: 'easy', label: '简单' },
    { value: 'medium', label: '中等' },
    { value: 'hard', label: '困难' }
  ];

  // 生成模拟资源数据
  function generateResources(): Resource[] {
    const titles = {
      exercise: [
        '二次函数综合练习', '古诗词理解题集', '英语语法专项训练', '牛顿定律应用题', '化学方程式配平练习',
        '几何证明题精选', '现代文阅读训练', '词汇记忆专项', '力学实验题', '有机化学基础题'
      ],
      video: [
        '函数图像变换详解', '诗歌鉴赏技巧', '英语时态系统讲解', '物理实验演示', '化学反应原理',
        '三角函数应用', '古文翻译方法', '英语口语练习', '电路分析技巧', '元素周期表规律'
      ],
      tutorial: [
        '数学解题思路指导', '作文写作技巧', '英语阅读策略', '物理公式推导', '化学实验安全',
        '立体几何方法', '文言文阅读', '英语听力技巧', '光学现象解释', '分子结构理论'
      ],
      test: [
        '函数单元测试', '语文基础知识检测', '英语综合能力测试', '物理概念理解测试', '化学基础测验',
        '数学思维训练', '文学常识测试', '英语词汇测验', '力学综合测试', '化学计算测试'
      ]
    };

    const matchReasons = [
      '你在函数题目上表现较弱，需要加强练习',
      '根据你的学习记录，这类题型是你的薄弱环节',
      '基于AI分析，推荐你学习这个知识点',
      '你最近在这个主题上提问较多，建议深入学习',
      '这是你下次考试的重点内容',
      '老师推荐的经典题型，值得练习',
      '与你当前学习进度匹配的内容',
      '帮助你巩固最近学过的知识点'
    ];

    const allResources: Resource[] = [];
    const resourceTypeKeys = Object.keys(titles) as (keyof typeof titles)[];
    
    resourceTypeKeys.forEach((type, typeIndex) => {
      titles[type].forEach((title, index) => {
        const subjectList = subjects.slice(1).map(s => s.value);
        const subject = subjectList[index % subjectList.length];
        
        allResources.push({
          id: `${type}-${index}`,
          title,
          description: `${title}的详细内容，帮助你快速掌握相关知识点和解题技巧。`,
          type: type as Resource['type'],
          subject,
          difficulty: ['easy', 'medium', 'hard'][index % 3] as Resource['difficulty'],
          tags: [subject, type === 'exercise' ? '练习' : type === 'video' ? '视频' : type === 'tutorial' ? '教程' : '测试'],
          matchReason: matchReasons[index % matchReasons.length],
          thumbnail: `https://picsum.photos/300/200?random=${typeIndex * 10 + index}`,
          duration: type === 'video' ? Math.floor(Math.random() * 30) + 10 : undefined,
          rating: Math.floor(Math.random() * 2) + 4, // 4-5星
          views: Math.floor(Math.random() * 5000) + 500,
          isBookmarked: Math.random() > 0.8,
          source: ['AI推荐', '专家精选', '热门内容', '最新更新'][index % 4]
        });
      });
    });

    return allResources;
  }

  // 过滤资源
  function filterResources() {
    const allResources = $resources;
    let filtered = allResources;

    // 按搜索关键词过滤
    if (searchQuery.trim()) {
      filtered = filtered.filter(resource => 
        resource.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
        resource.description.toLowerCase().includes(searchQuery.toLowerCase()) ||
        resource.tags.some(tag => tag.toLowerCase().includes(searchQuery.toLowerCase()))
      );
    }

    // 按类型过滤
    if (selectedType !== 'all') {
      filtered = filtered.filter(resource => resource.type === selectedType);
    }

    // 按学科过滤
    if (selectedSubject !== 'all') {
      filtered = filtered.filter(resource => resource.subject === selectedSubject);
    }

    // 按难度过滤
    if (selectedDifficulty !== 'all') {
      filtered = filtered.filter(resource => resource.difficulty === selectedDifficulty);
    }

    filteredResources.set(filtered);
  }

  // 获取类型图标
  function getTypeIcon(type: Resource['type']) {
    const icons = {
      exercise: '✏️',
      video: '🎥',
      tutorial: '📖',
      test: '📝'
    };
    return icons[type];
  }

  // 获取难度样式
  function getDifficultyStyle(difficulty: Resource['difficulty']) {
    switch (difficulty) {
      case 'hard':
        return 'bg-red-100 text-red-800';
      case 'medium':
        return 'bg-yellow-100 text-yellow-800';
      default:
        return 'bg-green-100 text-green-800';
    }
  }

  // 获取难度文本
  function getDifficultyText(difficulty: Resource['difficulty']) {
    switch (difficulty) {
      case 'hard': return '困难';
      case 'medium': return '中等';
      default: return '简单';
    }
  }

  // 切换收藏状态
  function toggleBookmark(resourceId: string) {
    resources.update(resourceList => 
      resourceList.map(resource => 
        resource.id === resourceId 
          ? { ...resource, isBookmarked: !resource.isBookmarked }
          : resource
      )
    );
    filterResources(); // 重新过滤以更新显示
  }

  // 添加到学习计划
  function addToPlan(resource: Resource) {
    alert(`已将"${resource.title}"添加到学习计划！`);
  }

  // 查看资源详情
  function viewResource(resource: Resource) {
    alert(`正在打开"${resource.title}"...（功能开发中）`);
  }

  // 刷新推荐
  async function refreshRecommendations() {
    isLoading = true;
    // 模拟API调用延迟
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // 重新生成资源（模拟获取新推荐）
    const newResources = generateResources();
    resources.set(newResources);
    filterResources();
    isLoading = false;
    
    alert('推荐已刷新！');
  }

  // 格式化观看次数
  function formatViews(views: number): string {
    if (views >= 1000) {
      return `${(views / 1000).toFixed(1)}k`;
    }
    return views.toString();
  }

  // 渲染星级评分
  function renderStars(rating: number): string {
    return '⭐'.repeat(rating) + '☆'.repeat(5 - rating);
  }

  onMount(() => {
    const initialResources = generateResources();
    resources.set(initialResources);
    filterResources();
  });

  // 监听过滤条件变化
  $: {
    searchQuery, selectedType, selectedSubject, selectedDifficulty;
    filterResources();
  }
</script>

<svelte:head>
  <title>个性化学习资源库</title>
</svelte:head>

<div class="min-h-screen bg-gray-50 py-6">
  <div class="max-w-6xl mx-auto px-4">
    <!-- 页面标题 -->
    <div class="mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">📚 个性化学习资源库</h1>
      <p class="text-gray-600">AI为你精选的学习资源，助力高效学习与成长</p>
    </div>

    <!-- 搜索和过滤区域 -->
    <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
      <!-- 搜索框 -->
      <div class="mb-4">
        <div class="relative">
          <input
            type="text"
            bind:value={searchQuery}
            placeholder="搜索资源标题、描述或标签..."
            class="w-full pl-10 pr-12 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 text-sm"
          />
          <div class="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400">
            🔍
          </div>
          {#if searchQuery}
            <button
              on:click={() => searchQuery = ''}
              class="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 hover:text-gray-600"
            >
              ✕
            </button>
          {/if}
        </div>
      </div>

      <!-- 过滤选项 -->
      <div class="flex flex-wrap gap-4">
        <!-- 资源类型 -->
        <div class="flex items-center gap-2">
          <span class="text-sm font-medium text-gray-700">类型：</span>
          <select
            bind:value={selectedType}
            class="border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            {#each resourceTypes as type}
              <option value={type.value}>{type.icon} {type.label}</option>
            {/each}
          </select>
        </div>

        <!-- 学科 -->
        <div class="flex items-center gap-2">
          <span class="text-sm font-medium text-gray-700">学科：</span>
          <select
            bind:value={selectedSubject}
            class="border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            {#each subjects as subject}
              <option value={subject.value}>{subject.label}</option>
            {/each}
          </select>
        </div>

        <!-- 难度 -->
        <div class="flex items-center gap-2">
          <span class="text-sm font-medium text-gray-700">难度：</span>
          <select
            bind:value={selectedDifficulty}
            class="border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            {#each difficulties as difficulty}
              <option value={difficulty.value}>{difficulty.label}</option>
            {/each}
          </select>
        </div>

        <!-- 刷新推荐按钮 -->
        <button
          on:click={refreshRecommendations}
          disabled={isLoading}
          class="ml-auto px-4 py-2 bg-blue-500 hover:bg-blue-600 disabled:bg-gray-300 text-white text-sm font-medium rounded-lg transition-colors flex items-center gap-2"
        >
          {#if isLoading}
            <div class="animate-spin h-4 w-4 border-2 border-white border-t-transparent rounded-full"></div>
          {:else}
            🔄
          {/if}
          刷新推荐
        </button>
      </div>
    </div>

    <!-- 资源统计 -->
    <div class="mb-6">
      <p class="text-sm text-gray-600">
        找到 <span class="font-semibold text-blue-600">{$filteredResources.length}</span> 个匹配的学习资源
      </p>
    </div>

    <!-- 资源列表 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {#each $filteredResources as resource (resource.id)}
        <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden transition-all duration-200 hover:shadow-lg hover:scale-[1.02]">
          <!-- 资源缩略图 -->
          <div class="relative h-48 bg-gray-100">
            {#if resource.thumbnail}
              <img
                src={resource.thumbnail}
                alt={resource.title}
                class="w-full h-full object-cover"
              />
            {:else}
              <div class="w-full h-full flex items-center justify-center text-6xl">
                {getTypeIcon(resource.type)}
              </div>
            {/if}
            
            <!-- 资源类型标签 -->
            <div class="absolute top-3 left-3">
              <span class="px-2 py-1 bg-black bg-opacity-75 text-white text-xs font-medium rounded-full">
                {getTypeIcon(resource.type)} {resourceTypes.find(t => t.value === resource.type)?.label}
              </span>
            </div>

            <!-- 收藏按钮 -->
            <button
              on:click={() => toggleBookmark(resource.id)}
              class="absolute top-3 right-3 w-8 h-8 bg-white bg-opacity-90 hover:bg-opacity-100 rounded-full flex items-center justify-center transition-all"
            >
              {resource.isBookmarked ? '❤️' : '🤍'}
            </button>

            <!-- 时长标签（仅视频） -->
            {#if resource.duration}
              <div class="absolute bottom-3 right-3">
                <span class="px-2 py-1 bg-black bg-opacity-75 text-white text-xs font-medium rounded">
                  {resource.duration}分钟
                </span>
              </div>
            {/if}
          </div>

          <!-- 资源信息 -->
          <div class="p-4">
            <div class="mb-3">
              <h3 class="text-lg font-semibold text-gray-900 mb-1 line-clamp-2">
                {resource.title}
              </h3>
              <p class="text-sm text-gray-600 line-clamp-2">
                {resource.description}
              </p>
            </div>

            <!-- 匹配理由 -->
            <div class="mb-3 p-3 bg-blue-50 rounded-lg border border-blue-200">
              <div class="flex items-start gap-2">
                <div class="text-blue-600 text-sm">🎯</div>
                <p class="text-sm text-blue-700 font-medium">
                  {resource.matchReason}
                </p>
              </div>
            </div>

            <!-- 标签 -->
            <div class="flex flex-wrap gap-2 mb-3">
              <span class="px-2 py-1 text-xs font-medium bg-indigo-100 text-indigo-800 rounded-full">
                {resource.subject}
              </span>
              <span class="px-2 py-1 text-xs font-medium {getDifficultyStyle(resource.difficulty)} rounded-full">
                {getDifficultyText(resource.difficulty)}
              </span>
              <span class="px-2 py-1 text-xs font-medium bg-gray-100 text-gray-800 rounded-full">
                {resource.source}
              </span>
            </div>

            <!-- 评分和观看次数 -->
            <div class="flex items-center justify-between text-xs text-gray-500 mb-4">
              <div class="flex items-center gap-1">
                <span>{renderStars(resource.rating)}</span>
                <span class="font-medium">{resource.rating}.0</span>
              </div>
              <div class="flex items-center gap-1">
                <span>👁</span>
                <span>{formatViews(resource.views)}</span>
              </div>
            </div>

            <!-- 操作按钮 -->
            <div class="flex gap-2">
              <button
                on:click={() => viewResource(resource)}
                class="flex-1 px-3 py-2 bg-blue-500 hover:bg-blue-600 text-white text-sm font-medium rounded-lg transition-colors"
              >
                开始学习
              </button>
              <button
                on:click={() => addToPlan(resource)}
                class="px-3 py-2 border border-gray-300 text-gray-700 hover:bg-gray-50 text-sm font-medium rounded-lg transition-colors"
              >
                📅
              </button>
            </div>
          </div>
        </div>
      {/each}
    </div>

    <!-- 空状态 -->
    {#if $filteredResources.length === 0 && !isLoading}
      <div class="text-center py-12">
        <div class="text-6xl mb-4">🔍</div>
        <h3 class="text-lg font-medium text-gray-900 mb-2">没有找到匹配的资源</h3>
        <p class="text-gray-500 mb-4">尝试调整搜索条件或过滤选项</p>
        <button
          on:click={() => {
            searchQuery = '';
            selectedType = 'all';
            selectedSubject = 'all';
            selectedDifficulty = 'all';
          }}
          class="px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white text-sm font-medium rounded-lg transition-colors"
        >
          清除所有过滤条件
        </button>
      </div>
    {/if}

    <!-- 加载状态 -->
    {#if isLoading}
      <div class="flex justify-center py-12">
        <div class="flex items-center gap-3 text-gray-600">
          <div class="animate-spin h-6 w-6 border-2 border-blue-500 border-t-transparent rounded-full"></div>
          <span>正在刷新推荐...</span>
        </div>
      </div>
    {/if}

    <!-- AI推荐说明 -->
    <div class="mt-8 bg-gradient-to-r from-purple-50 to-blue-50 rounded-xl p-6 border border-purple-200">
      <div class="flex items-start gap-3">
        <div class="text-purple-600 text-xl">🤖</div>
        <div>
          <h4 class="text-sm font-medium text-purple-900 mb-1">AI智能推荐</h4>
          <p class="text-sm text-purple-700">
            资源推荐基于你的学习历史、知识薄弱点和学习目标。AI会持续优化推荐算法，为你提供最适合的学习内容。
          </p>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
  .line-clamp-2 {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
</style>