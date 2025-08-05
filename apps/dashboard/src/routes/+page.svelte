<script lang="ts">
  import { goto } from '$app/navigation';

  const modules = [
    {
      id: 'chat',
      title: 'AI学习助手',
      description: '智能问答，支持图文对话',
      icon: '🤖',
      color: 'from-blue-500 to-blue-600',
      features: ['文本提问', '图片上传', 'AI解答', '流式回复'],
      path: '/chat'
    },
    {
      id: 'plan',
      title: '个性化学习计划',
      description: '每日任务规划与打卡系统',
      icon: '📅',
      color: 'from-green-500 to-green-600',
      features: ['任务管理', '打卡系统', '进度跟踪', '智能规划'],
      path: '/plan'
    },
    {
      id: 'library',
      title: '学习资源库',
      description: 'AI推荐的个性化学习资源',
      icon: '📚',
      color: 'from-purple-500 to-purple-600',
      features: ['智能推荐', '分类筛选', '资源收藏', '学习跟踪'],
      path: '/library'
    },
    {
      id: 'dashboard',
      title: '学习分析报告',
      description: '数据分析与成长档案',
      icon: '📊',
      color: 'from-orange-500 to-orange-600',
      features: ['能力分析', '学习曲线', '活跃度统计', 'AI诊断'],
      path: '/dashboard'
    }
  ];

  const stats = {
    totalUsers: '10,000+',
    totalLearningHours: '50,000+',
    totalQuestions: '100,000+',
    satisfaction: '98%'
  };

  function navigateToModule(path: string) {
    goto(path);
  }
</script>

<svelte:head>
  <title>智能辅学平台 - 基于大模型驱动的个性化学习助手</title>
  <meta name="description" content="提供图文问答、个性化学习计划、专属学习资源推荐与AI学情分析，全面助力学生高效成长">
</svelte:head>

<div class="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
  <!-- 顶部导航栏 -->
  <nav class="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 py-4">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="text-2xl">🧠</div>
          <h1 class="text-xl font-bold text-gray-900">智能辅学平台</h1>
        </div>
        <div class="hidden md:flex items-center gap-6 text-sm text-gray-600">
          <a href="#features" class="hover:text-gray-900 transition-colors">功能特色</a>
          <a href="#stats" class="hover:text-gray-900 transition-colors">平台数据</a>
          <a href="#contact" class="hover:text-gray-900 transition-colors">联系我们</a>
        </div>
      </div>
    </div>
  </nav>

  <!-- 主页标题区 -->
  <section class="pt-16 pb-12">
    <div class="max-w-7xl mx-auto px-4 text-center">
      <div class="max-w-4xl mx-auto">
        <h2 class="text-5xl md:text-6xl font-bold text-gray-900 mb-6 leading-tight">
          基于大模型驱动的
          <span class="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
            智能辅学平台
          </span>
        </h2>
        <p class="text-xl text-gray-600 mb-8 leading-relaxed">
          提供图文问答、个性化学习计划、专属学习资源推荐与AI学情分析<br/>
          全面助力学生高效成长，让学习更智能、更有趣、更高效
        </p>
        <div class="flex flex-col sm:flex-row gap-4 justify-center">
          <button 
            on:click={() => navigateToModule('/chat')}
            class="px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold rounded-xl hover:from-blue-700 hover:to-purple-700 transition-all duration-300 transform hover:scale-105 shadow-lg"
          >
            🚀 立即体验AI助手
          </button>
          <button 
            on:click={() => navigateToModule('/dashboard')}
            class="px-8 py-4 border-2 border-gray-300 text-gray-700 font-semibold rounded-xl hover:border-gray-400 hover:bg-gray-50 transition-all duration-300"
          >
            📊 查看学习报告
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- 核心功能模块 -->
  <section id="features" class="py-16">
    <div class="max-w-7xl mx-auto px-4">
      <div class="text-center mb-16">
        <h3 class="text-3xl font-bold text-gray-900 mb-4">✨ 四大核心功能模块</h3>
        <p class="text-gray-600 text-lg">每个模块都经过精心设计，为你提供最佳的学习体验</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
        {#each modules as module}
          <div class="group cursor-pointer" on:click={() => navigateToModule(module.path)}>
            <div class="bg-white rounded-2xl shadow-lg hover:shadow-xl transition-all duration-300 overflow-hidden border border-gray-100 group-hover:border-gray-200">
              <!-- 卡片头部 -->
              <div class="bg-gradient-to-r {module.color} p-6 text-white">
                <div class="flex items-center gap-4">
                  <div class="text-4xl">{module.icon}</div>
                  <div>
                    <h4 class="text-xl font-semibold mb-1">{module.title}</h4>
                    <p class="text-blue-100 text-sm">{module.description}</p>
                  </div>
                </div>
              </div>

              <!-- 卡片内容 -->
              <div class="p-6">
                <div class="grid grid-cols-2 gap-3 mb-6">
                  {#each module.features as feature}
                    <div class="flex items-center gap-2 text-sm text-gray-600">
                      <div class="w-2 h-2 bg-gradient-to-r {module.color} rounded-full"></div>
                      {feature}
                    </div>
                  {/each}
                </div>

                <button class="w-full py-3 bg-gradient-to-r {module.color} text-white font-medium rounded-lg hover:shadow-lg transition-all duration-300 group-hover:scale-[1.02]">
                  进入 {module.title}
                </button>
              </div>
            </div>
          </div>
        {/each}
      </div>
    </div>
  </section>

  <!-- 平台数据展示 -->
  <section id="stats" class="py-16 bg-white/50">
    <div class="max-w-7xl mx-auto px-4">
      <div class="text-center mb-12">
        <h3 class="text-3xl font-bold text-gray-900 mb-4">📈 平台数据一览</h3>
        <p class="text-gray-600 text-lg">数字见证成长，数据体现价值</p>
      </div>

      <div class="grid grid-cols-2 md:grid-cols-4 gap-8">
        <div class="text-center">
          <div class="bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-2xl p-6 mb-4">
            <div class="text-3xl font-bold">{stats.totalUsers}</div>
            <div class="text-blue-100 text-sm">注册用户</div>
          </div>
          <p class="text-gray-600 text-sm">累计服务学生数量</p>
        </div>

        <div class="text-center">
          <div class="bg-gradient-to-r from-green-500 to-green-600 text-white rounded-2xl p-6 mb-4">
            <div class="text-3xl font-bold">{stats.totalLearningHours}</div>
            <div class="text-green-100 text-sm">学习时长</div>
          </div>
          <p class="text-gray-600 text-sm">平台累计学习小时</p>
        </div>

        <div class="text-center">
          <div class="bg-gradient-to-r from-purple-500 to-purple-600 text-white rounded-2xl p-6 mb-4">
            <div class="text-3xl font-bold">{stats.totalQuestions}</div>
            <div class="text-purple-100 text-sm">问答次数</div>
          </div>
          <p class="text-gray-600 text-sm">AI助手解答问题数</p>
        </div>

        <div class="text-center">
          <div class="bg-gradient-to-r from-orange-500 to-orange-600 text-white rounded-2xl p-6 mb-4">
            <div class="text-3xl font-bold">{stats.satisfaction}</div>
            <div class="text-orange-100 text-sm">满意度</div>
          </div>
          <p class="text-gray-600 text-sm">用户满意度评分</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 特色亮点 -->
  <section class="py-16">
    <div class="max-w-7xl mx-auto px-4">
      <div class="text-center mb-12">
        <h3 class="text-3xl font-bold text-gray-900 mb-4">🌟 平台特色亮点</h3>
        <p class="text-gray-600 text-lg">先进技术与教育理念的完美结合</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div class="text-center p-6">
          <div class="w-16 h-16 bg-gradient-to-r from-blue-500 to-purple-600 rounded-2xl flex items-center justify-center text-white text-2xl mx-auto mb-4">
            🧠
          </div>
          <h4 class="text-xl font-semibold text-gray-900 mb-3">大模型驱动</h4>
          <p class="text-gray-600 leading-relaxed">
            基于先进的大语言模型，提供智能化的学习辅导和个性化建议，让AI成为你的专属学习伙伴。
          </p>
        </div>

        <div class="text-center p-6">
          <div class="w-16 h-16 bg-gradient-to-r from-green-500 to-blue-500 rounded-2xl flex items-center justify-center text-white text-2xl mx-auto mb-4">
            🎯
          </div>
          <h4 class="text-xl font-semibold text-gray-900 mb-3">个性化定制</h4>
          <p class="text-gray-600 leading-relaxed">
            深度分析学习数据，为每位学生量身定制学习计划和资源推荐，实现真正的因材施教。
          </p>
        </div>

        <div class="text-center p-6">
          <div class="w-16 h-16 bg-gradient-to-r from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center text-white text-2xl mx-auto mb-4">
            📊
          </div>
          <h4 class="text-xl font-semibold text-gray-900 mb-3">数据可视化</h4>
          <p class="text-gray-600 leading-relaxed">
            直观展示学习进度和能力分析，通过雷达图、曲线图等可视化工具，让成长轨迹一目了然。
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- 底部导航快速入口 -->
  <section class="py-12 bg-gradient-to-r from-gray-900 to-gray-800 text-white">
    <div class="max-w-7xl mx-auto px-4">
      <div class="text-center mb-8">
        <h3 class="text-2xl font-bold mb-2">🚀 开始你的智能学习之旅</h3>
        <p class="text-gray-300">选择任意模块开始体验</p>
      </div>

      <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
        {#each modules as module}
          <button
            on:click={() => navigateToModule(module.path)}
            class="p-4 bg-white/10 hover:bg-white/20 rounded-xl transition-all duration-300 text-center group"
          >
            <div class="text-3xl mb-2 group-hover:scale-110 transition-transform duration-300">
              {module.icon}
            </div>
            <div class="text-sm font-medium">{module.title}</div>
          </button>
        {/each}
      </div>
    </div>
  </section>

  <!-- 页脚 -->
  <footer id="contact" class="bg-gray-900 text-white py-8">
    <div class="max-w-7xl mx-auto px-4">
      <div class="text-center">
        <div class="flex items-center justify-center gap-3 mb-4">
          <div class="text-2xl">🧠</div>
          <h4 class="text-xl font-bold">智能辅学平台</h4>
        </div>
        <p class="text-gray-400 mb-4">
          基于大模型驱动的智能辅学平台，让学习更高效
        </p>
        <div class="flex justify-center gap-6 text-sm text-gray-400">
          <span>© 2024 智能辅学平台</span>
          <span>·</span>
          <span>AI驱动教育创新</span>
          <span>·</span>
          <span>个性化学习体验</span>
        </div>
      </div>
    </div>
  </footer>
</div>

<style>
  :global(html) {
    scroll-behavior: smooth;
  }
</style>
