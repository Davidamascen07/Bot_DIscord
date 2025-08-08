import { Client, GatewayIntentBits } from 'discord.js';
import { token } from './config.js';
import play from 'play-dl';
import ytdl from 'ytdl-core';
import ytdlDiscord from 'ytdl-core-discord';

const client = new Client({
    intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent,
        GatewayIntentBits.GuildVoiceStates
    ]
});

client.once('ready', () => {
    console.log(`Bot ${client.user.tag} está online.`);
});

client.on('messageCreate', async message => {
    if (message.author.bot) return;

    if (message.content === '!venha_mochila') {
        if (message.member.voice.channel) {
            const { joinVoiceChannel } = await import('@discordjs/voice');
            joinVoiceChannel({
                channelId: message.member.voice.channel.id,
                guildId: message.guild.id,
                adapterCreator: message.guild.voiceAdapterCreator
            });
            message.reply('Cheguei Porraaaaa!');
        } else {
            message.reply('Você é BURRO? Entra na call seu ruim.');
        }
    }

    if (message.content === '!info') {
        const guild = message.guild;
        message.reply(`Servidor: ${guild.name}\nMembros: ${guild.memberCount}`);
    }

    if (message.content.startsWith('!enquete ')) {
        const pergunta = message.content.replace('!enquete ', '');
        const poll = await message.channel.send(`📊 **Enquete:** ${pergunta}`);
        await poll.react('👍');
        await poll.react('👎');
    }

    if (message.content === '!mensagem') {
        message.channel.send('Sou o melhor de todos, o dono da bola!');
    }

    if (message.content === '!mensagem_motivacional') {
        message.channel.send('Melhore!');
    }

    if (message.content.startsWith('!tocar ')) {
        const query = message.content.replace('!tocar ', '').trim();
        if (!message.member.voice.channel) {
            message.reply('Você precisa estar em um canal de voz!');
            return;
        }
        const { joinVoiceChannel, createAudioPlayer, createAudioResource, AudioPlayerStatus } = await import('@discordjs/voice');
        const connection = joinVoiceChannel({
            channelId: message.member.voice.channel.id,
            guildId: message.guild.id,
            adapterCreator: message.guild.voiceAdapterCreator
        });

        let url = query;
        // Se for link do YouTube, valida se é realmente um link
        if (query.startsWith('http')) {
            // Valida se é um link do YouTube usando regex
            const youtubeRegex = /^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+/;
            if (!youtubeRegex.test(url)) {
                message.reply('O link informado não é do YouTube!');
                return;
            }
        } else {
            // Busca o vídeo pelo nome usando play-dl (mantido para busca)
            let yt_info = await play.search(query, { limit: 1 });
            if (!yt_info || yt_info.length === 0 || !yt_info[0].url) {
                message.reply('Música não encontrada!');
                return;
            }
            url = yt_info[0].url;
        }

        try {
            const stream = await ytdlDiscord(url, { filter: 'audioonly', quality: 'highestaudio' });
            const resource = createAudioResource(stream);
            const player = createAudioPlayer();
            player.play(resource);
            connection.subscribe(player);

            player.on(AudioPlayerStatus.Idle, () => {
                connection.destroy();
            });

            message.reply(`Tocando: ${url}`);
        } catch (err) {
            console.error('Erro ytdl-core:', err);
            message.reply(`Erro ao tentar tocar a música. Detalhes: ${err.message || err}`);
        }
    }

});

client.login(token);

// ...existing code...

